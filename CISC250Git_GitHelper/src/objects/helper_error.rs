// Nathaniel C. Moratto
// April 21st, 2026
// Git Helper - Helper Error

pub enum HelperError {
    UnableToFetchCurrentDir,
    InvalidCommand(String),
    CoreError(String),
    GitError(String),
    CommandError(String, String),
}

impl std::fmt::Display for HelperError {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        match self {
            HelperError::UnableToFetchCurrentDir => write!(f, "Unable to fetch the current directory."),
            HelperError::InvalidCommand(cmd) => write!(f, "{cmd} is not a valid command."),
            HelperError::CoreError(err) => write!(f, "There was a core error:\n\t{err}"),
            HelperError::GitError(err) => write!(f, "There was a git error:\n\t{err}"),
            HelperError::CommandError(command_name, err) =>
                write!(f, "There was an error while running the {command_name} command:\n   {err}")
        }
    }
}