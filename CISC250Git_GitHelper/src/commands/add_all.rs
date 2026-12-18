use crate::commands::command::Command;
use crate::handles::command_handle::CommandHandler;
use crate::objects::helper_error::HelperError;
use crate::objects::util::Util;
use git2::{IndexAddOption, Repository};

fn has_unstaged_changes(repository: &Repository) -> Result<bool, HelperError> {
    let statuses = repository.statuses(None)
        .map_err(|err| HelperError::GitError(err.to_string()))?;

    let has_unstaged_changes = statuses
        .iter().any(|status| status.status() != git2::Status::CURRENT);

    Ok(has_unstaged_changes)
}

pub struct AddAllCommand;

impl Command for AddAllCommand {
    fn name(&self) -> String {
        String::from("Add All")
    }

    fn alias(&self) -> Vec<String> {
        Vec::from([String::from("addall"), String::from("aa")])
    }

    fn short_description(&self) -> String {
        String::from("Adds all untracked files to the staging area.")
    }

    fn usage(&self) -> String {
        String::from("git helper addall [path]")
    }

    fn manual(&self) -> String {
        todo!()
    }

    fn execute(&self, command_handler: &CommandHandler, args: Vec<String>) -> Result<(), HelperError> {
        let repository = Util::get_repo(args.first())?;

        let has_unstaged_changes = has_unstaged_changes(&repository)?;
        if !has_unstaged_changes {
            return Err(HelperError::CommandError(self.name(), String::from("No unstaged changes found.")));
        }

        let mut index = repository.index()
            .map_err(|_| HelperError::CommandError(
                self.name(),
                String::from("Could not get the repository's index.")
            ))?;

        index.add_all(["*"].iter(), IndexAddOption::DEFAULT, None)
            .map_err(|err| HelperError::GitError(err.to_string()))?;

        index.write()
            .map_err(|err| HelperError::GitError(err.to_string()))?;

        let oid = index.write_tree()
            .map_err(|err| HelperError::GitError(err.to_string()))?;

        command_handler.set_tree_oid(oid);

        println!("🏁 All unstaged changes have been added to the staging area.");
        Ok(())
    }
}