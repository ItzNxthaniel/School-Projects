use crate::commands::command::Command;
use crate::handles::command_handle::CommandHandler;
use crate::objects::helper_error::HelperError;

pub struct PullCommand;

impl Command for PullCommand {
    fn name(&self) -> String {
        String::from("Pull")
    }

    fn alias(&self) -> Vec<String> {
        Vec::from([String::from("pull")])
    }

    fn short_description(&self) -> String {
        String::from("Pulls changes from the remote repository.")
    }

    fn usage(&self) -> String {
        String::from("git helper pull [path]")
    }

    fn manual(&self) -> String {
        todo!()
    }

    fn execute(&self, command_handler: &CommandHandler, args: Vec<String>) -> Result<(), HelperError> {
        todo!()
    }
}