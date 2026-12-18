use crate::commands::command::Command;
use crate::handles::command_handle::CommandHandler;
use crate::objects::helper_error::HelperError;
use crate::objects::util::Util;

pub struct CommitCommand;

impl Command for CommitCommand {
    fn name(&self) -> String {
        String::from("Commit")
    }

    fn alias(&self) -> Vec<String> {
        Vec::from([String::from("commit"), String::from("c")])
    }

    fn short_description(&self) -> String {
        // IntelliSense wanted to say "Commits all changes to the staging area."
        String::from("Commits all changes to the local repository.")
    }

    fn usage(&self) -> String {
        String::from("git helper commit [path]")
    }

    fn manual(&self) -> String {
        todo!()
    }

    fn execute(&self, command_handler: &CommandHandler, args: Vec<String>) -> Result<(), HelperError> {
        let repository = Util::get_repo(args.first())?;

        unimplemented!();

        Ok(())
    }
}