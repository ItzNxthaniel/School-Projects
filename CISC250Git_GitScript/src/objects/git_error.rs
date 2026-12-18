pub enum GitError {
    InvalidURL,
    RemoteNotFound,
    HeadNotFound,
    HeadCommitNotFound,
    IndexNotFound,
    TreeNotFound,
    SignatureError,
    NoStatusFound,
    NotARepo,
    CloneFailed(String),
    BranchCreationFailed(String),
    BranchSwitchFailed(String),
    AddFailed(String),
    IndexWriteFailed(String),
    ConfigNotReachable(String),
    CommitFailed(String),
    PushFailed(String),
}

impl std::fmt::Display for GitError {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        match self {
            GitError::InvalidURL => write!(f, "The supplied URL was invalid."),
            GitError::CloneFailed(msg) => write!(f, "The was an error while cloning the repository:\n\t{}", msg),
            GitError::RemoteNotFound => write!(f, "The remote was not found."),
            GitError::HeadNotFound => write!(f, "The head was not found."),
            GitError::HeadCommitNotFound => write!(f, "The head commit was not found."),
            GitError::BranchCreationFailed(msg) => write!(f, "There was an error while creating the branch:\n\t{}", msg),
            GitError::BranchSwitchFailed(msg) => write!(f, "There was an error while switching to the branch:\n\t{}", msg),
            GitError::IndexNotFound => write!(f, "The index was not found."),
            GitError::AddFailed(msg) => write!(f, "There was an error while adding the files:\n\t{}", msg),
            GitError::IndexWriteFailed(msg) => write!(f, "There was an error while writing to the index:\n\t{}", msg),
            GitError::ConfigNotReachable(msg) => write!(f, "There was an error while accessing the config:\n\t{}", msg),
            GitError::TreeNotFound => write!(f, "The tree was not found."),
            GitError::SignatureError => write!(f, "There was an error while creating the signature."),
            GitError::CommitFailed(msg) => write!(f, "There was an error while committing the changes:\n\t{}", msg),
            GitError::NoStatusFound => write!(f, "No file statuses were found."),
            GitError::NotARepo => write!(f, "The current directory is not a git repository."),
            GitError::PushFailed(msg) => write!(f, "There was an error while pushing the changes:\n\t{}", msg),
        }
    }
}