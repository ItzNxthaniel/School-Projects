use crate::commands::command::Command;
use crate::handles::command_handle::CommandHandler;
use crate::objects::helper_error::HelperError;
use git2::build::RepoBuilder;
use git2::{FetchOptions, Repository};
use std::fs;
use url::Url;

pub struct SetupCommand;

/// Determines the repository name from a given URL or from an optional user-provided string.
///
/// # Arguments
///
/// * `repo_url` - A `Url` object representing the repository URL.
/// * `repo_name` - An `Option<String>` that may contain a user-provided repository name.
///
/// # Explanation
/// The code below seems like a little bit of a hack and a mess, but here's what it does:
///
/// First it checks if the user provided a name for their repository,
/// this mimics the `git clone url name_of_repo` format, where it will clone the repository,
/// from the url provided, and name the directory based on the name provided.
///
/// If no name is provided, then it determines the name of the repository based on the url.
fn get_repo_name(repo_url: Url, repo_name: Option<&String>) -> Result<String, HelperError> {
    let repo_name = if let Some(name) = repo_name {
        name.clone()
    } else {
        /*
            This is the part that determines the name of the repository based on the url.

            It gets the path segments of the url AND gets the last segment of the path segments.
            The `and_then` is important here; this means that the first one has to return Some
            to get to the second part. We can think of this like an old if check.

            (I am pretty sure I mixed in different languages here, but it gets the point across.)
            if path.segments != null && path.segments[-1] != null {}

            Finally, it makes sure that it returns Ok (both of these return an option, but ok_or_else
            maps this to a result, and we can use it.)
            If both are ok, then we can take the string. Otherwise, we return an error.
         */
        let last_segment = repo_url
            .path_segments()
            .and_then(|mut segments| segments.next_back())
            .ok_or_else(|| HelperError::CommandError(String::from("Setup"),
                String::from("Could not determine a repository name.")
            ))?;

        // We take the last segment and strip the .git suffix if it exists, if not, we just
        // return the last segment. And the final cherry on top is to convert it to a string.
        last_segment
            .strip_suffix(".git")
            .unwrap_or(last_segment)
            .to_string()
    };

    Ok(repo_name)
}

fn is_good_path(repo_path: String) -> Result<(), HelperError> {
    if Repository::open(&repo_path).is_ok() {
        return Err(HelperError::CommandError(String::from("Setup"), String::from("Already a git repository.")));
    }

    let current_dir = std::env::current_dir()
        .map_err(|_| HelperError::UnableToFetchCurrentDir)?;

    let path = current_dir.join(&repo_path);

    if path.is_dir() && let Ok(children) = fs::read_dir(path.clone())
        && children.count() > 0 {
        return Err(HelperError::CommandError(String::from("Setup"), String::from("The supplied path is not empty.")))
    }

    Ok(())
}

fn clone_repo(repo_url: Url, repo_path: String) -> Result<Repository, HelperError> {
    let mut fetch_options = FetchOptions::new();
    fetch_options.remote_callbacks(CommandHandler::generate_callbacks());

    let mut repo_builder = RepoBuilder::new();
    repo_builder.fetch_options(fetch_options);

    match repo_builder.clone(repo_url.as_str(), repo_path.as_ref()) {
        Ok(repo) => Ok(repo),
        Err(err) => Err(HelperError::GitError(err.to_string()))
    }

}

fn confirm_remote(repo: &Repository) -> Result<(), HelperError> {
    match repo.find_remote("origin") {
        Ok(_) => { println!("Successfully confirmed remote link."); Ok(())},
        Err(_) => {
            let mut user_entry = String::new();

            println!("Please enter the remote URL: ");
            std::io::stdin().read_line(&mut user_entry)
                .expect("❌ Failed to read line.");

            repo.remote_set_url("origin", user_entry.as_str())
                .map_err(|err| HelperError::GitError(err.to_string()))?;

            println!("Successfully set remote link.");
            Ok(())
        }
    }
}

impl Command for SetupCommand {
    fn name(&self) -> String {
        String::from("Setup")
    }

    fn alias(&self) -> Vec<String> {
        Vec::from([String::from("setup"), String::from("s")])
    }

    fn short_description(&self) -> String {
        String::from("Clones a git repository and confirms the remote is linked properly.")
    }

    fn usage(&self) -> String {
        String::from("git helper setup <url> [name]")
    }

    fn manual(&self) -> String {
        todo!()
    }

    fn execute(&self, _: &CommandHandler, args: Vec<String>) -> Result<(), HelperError> {
        if args.is_empty() {
            return Err(HelperError::CommandError(
                self.name(),
                format!("Invalid number of arguments.\n   usage: {}", self.usage())
            ));
        }

        let repo_url: String = args[0].clone();
        let repo_url = match Url::parse(&repo_url) {
            Ok(url) => url,
            Err(_) => return Err(HelperError::CommandError(self.name(), String::from("Invalid URL.")))
        };

        let repo_path = get_repo_name(repo_url.clone(), args.get(1))?
            .replace("/", std::path::MAIN_SEPARATOR_STR);

        // Call check to see if the path is good and valid to be cloned into.
        is_good_path(repo_path.clone())?;

        println!("Cloning {} into {}...", repo_url, repo_path);

        let repo = clone_repo(repo_url, repo_path)?;
        println!("Successfully cloned repository.");

        confirm_remote(&repo)?;
        
        Ok(())
    }
}