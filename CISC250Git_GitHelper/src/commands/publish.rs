use crate::commands::command::Command;
use crate::handles::command_handle::CommandHandler;
use crate::objects::helper_error::HelperError;

pub struct PublishCommand;

impl Command for PublishCommand {
    fn name(&self) -> String {
        String::from("Publish")
    }

    fn alias(&self) -> Vec<String> {
        Vec::from([String::from("publish"), String::from("p")])
    }

    fn short_description(&self) -> String {
        String::from("Prepares and pushes all changes to the remote repository.")
    }

    fn usage(&self) -> String {
        String::from("git helper publish [path] [-m <message>]")
    }

    fn manual(&self) -> String {
        todo!()
    }

    fn execute(&self, command_handler: &CommandHandler, args: Vec<String>) -> Result<(), HelperError> {
        todo!()
    }
}