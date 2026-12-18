use crate::commands::command::Command;
use crate::handles::command_handle::CommandHandler;
use crate::objects::helper_error::HelperError;

pub struct HelpCommand;
impl Command for HelpCommand {
    fn name(&self) -> String {
        String::from("Help")
    }

    fn alias(&self) -> Vec<String> {
        Vec::from([String::from("help"), String::from("h")])
    }

    fn short_description(&self) -> String {
        String::from("Displays help information.")
    }

    fn usage(&self) -> String {
        String::from("git helper help [command]")
    }

    fn manual(&self) -> String {
        String::from("help")
    }

    fn execute(&self, command_handler: &CommandHandler, args: Vec<String>) -> Result<(), HelperError> {
        if args.is_empty() {
            let usage = String::from("Format: git helper [command] [args]");

            let commands = format!("Commands:\n{}",
                command_handler.commands.values()
                    .map(|command|
                        format!("  - git helper {} [args] ({})",
                                command.alias()[0], command.short_description()))
                    .collect::<Vec<String>>().join("\n")
            );

            let example = String::from("git helper help publish");

            println!("Git Helper:\n{usage}\n\n{commands}\n\nExamples:\n{example}");
        }

        Ok(())
    }
}
