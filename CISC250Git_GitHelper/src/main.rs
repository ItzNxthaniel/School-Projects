// Nathaniel C. Moratto
// April 21st, 2026
// Git Helper - Main

mod handles;
mod objects;
mod commands;

use crate::handles::arg_handle::ArgHandle;
use crate::objects::helper_error::HelperError;

fn handle_error(error: HelperError) {
    println!("❌ Git Helper - Fatal Error: {}", error);
    std::process::exit(1);
}

fn main() {
    let mut command_handler = handles::command_handle::CommandHandler::new();
    let arg_handle = ArgHandle::from_args(std::env::args());

    let command = command_handler.execute_command(arg_handle.command.unwrap_or(String::from("help")), arg_handle.args);
    if let Err(error) = command {
        handle_error(error);
    }
}