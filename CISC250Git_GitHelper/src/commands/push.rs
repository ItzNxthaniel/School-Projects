use crate::commands::command::Command;
use crate::handles::command_handle::CommandHandler;
use crate::objects::helper_error::HelperError;
use crate::objects::util::Util;
use git2::Repository;

pub struct PushCommand;

impl Command for PushCommand {
    fn name(&self) -> String {
        String::from("Push")
    }

    fn alias(&self) -> Vec<String> {
        Vec::from([String::from("push"), String::from("pu")])
    }

    fn short_description(&self) -> String {
        String::from("Pushes all commited changes to the remote repository.")
    }

    fn usage(&self) -> String {
        String::from("git helper push [path]")
    }

    fn manual(&self) -> String {
        todo!()
    }

    fn execute(&self, command_handler: &CommandHandler, args: Vec<String>) -> Result<(), HelperError> {
        let repository: Repository = Util::get_repo(args.first())?;

        Ok(())
    }
}