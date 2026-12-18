use git2::Repository;
use crate::objects::helper_error::HelperError;

pub struct Util;

impl Util {
    pub fn get_repo(path: Option<&String>) -> Result<Repository, HelperError> {
        // If the user provided a path, then we open the repository from that path.
        if let Some(path) = path {
            Repository::open(path)
                .map_err(|_| HelperError::CommandError(
                    String::from("Pack"),
                    String::from("Current directory is not a git repository."))
                )
        // Otherwise, we open the repository from the current directory.
        } else {
            let current_dir = std::env::current_dir()
                .map_err(|_| HelperError::UnableToFetchCurrentDir)?;

            Repository::open(&current_dir)
                .map_err(|_| HelperError::CommandError(
                    String::from("Pack"),
                    String::from("Current directory is not a git repository."))
                )
        }
    }
}