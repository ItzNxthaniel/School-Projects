use crate::handles::command_handle::CommandHandler;
use crate::objects::helper_error::HelperError;

pub trait Command {
    fn name(&self) -> String;
    fn alias(&self) -> Vec<String>;
    fn short_description(&self) -> String;
    fn usage(&self) -> String;
    fn manual(&self) -> String;
    fn execute(&self, command_handler: &CommandHandler, args: Vec<String>) -> Result<(), HelperError>;
}