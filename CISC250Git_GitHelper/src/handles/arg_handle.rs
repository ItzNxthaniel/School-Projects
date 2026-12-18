// Nathaniel C. Moratto
// April 21st, 2026
// Git Helper - Arg Handle
pub struct ArgHandle {
    pub command: Option<String>,
    pub args: Vec<String>,
}

impl ArgHandle {
    pub fn from_args(args: std::env::Args) -> ArgHandle {
        let mut arg_handle: ArgHandle = ArgHandle { command: None, args: Vec::new() };

        arg_handle.args = args.collect();
        arg_handle.args.remove(0);
        if arg_handle.args.first() == Some(&String::from("--")) ||
            arg_handle.args.first() == Some(&String::from("-")) {
            arg_handle.args.remove(0);
        }

        if let Some(arg) = arg_handle.args.first() {
            let command_name = arg.to_lowercase();
            arg_handle.command = Some(command_name);

            arg_handle.args.remove(0);
        }

        arg_handle
    }
}