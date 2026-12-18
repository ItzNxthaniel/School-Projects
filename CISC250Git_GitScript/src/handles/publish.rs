// Nathaniel C. Moratto
// CISC-250
// April 2nd, 2026

use git2::{Cred, CredentialType, IndexAddOption, Oid, PushOptions, RemoteCallbacks, Repository, Signature};
use crate::objects::GitError;

fn has_unstaged_changes(repository: &Repository) -> Result<bool, GitError> {
    let statuses = repository.statuses(None).map_err(|_| GitError::NoStatusFound)?;

    let has_unstaged_changes = statuses.
        iter()
        .any(|status| {
            let status = status.status();
            status.contains(git2::Status::WT_NEW) ||
            status.contains(git2::Status::WT_MODIFIED) ||
            status.contains(git2::Status::WT_DELETED) ||
            status.contains(git2::Status::WT_TYPECHANGE) ||
            status.contains(git2::Status::WT_RENAMED) ||
            status.contains(git2::Status::WT_UNREADABLE)
        });

    Ok(has_unstaged_changes)
}

fn add_all(repository: &Repository) -> Result<Oid, GitError> {
    let mut index = repository.index().map_err(|_| GitError::IndexNotFound)?;
    index.add_all(["*"].iter(), IndexAddOption::DEFAULT, None).map_err(|err| GitError::AddFailed(err.to_string()))?;
    match index.write_tree() {
        Ok(oid) => Ok(oid),
        Err(err) => Err(GitError::IndexWriteFailed(err.to_string()))
    }
}

fn commit(repository: &Repository, tree_id: Oid) -> Result<(), GitError> {
    let mut username: String = String::new();
    let mut email: String = String::new();

    let config = repository.config()
        .map_err(|err| GitError::ConfigNotReachable(err.to_string()))?
        .snapshot()
        .map_err(|err| GitError::ConfigNotReachable(err.to_string()))?;

    let username = match config.get_string("user.name") {
        Ok(username) => username,
        Err(_) => {
            println!("Please enter a username:");
            std::io::stdin()
                .read_line(&mut username)
                .expect("⛔️ Failed to read line.");

            username.trim().replace("\"", "")
        }
    };

    let email = match config.get_string("user.email") {
        Ok(email) => email,
        Err(_) => {
            println!("Please enter an email:");
            std::io::stdin()
                .read_line(&mut email)
                .expect("⛔️ Failed to read line.");

            email.trim().replace("\"", "")
        }
    };

    let tree = repository.find_tree(tree_id).map_err(|_| GitError::TreeNotFound)?;
    let commit_sig = Signature::now(&username, &email).map_err(|_| GitError::SignatureError)?;

    let parent_commit = repository.head().map_err(|_| GitError::HeadNotFound)?
        .peel_to_commit().map_err(|_| GitError::HeadCommitNotFound)?;

    let mut message = String::new();

    println!("Please enter a commit message:");
    std::io::stdin()
        .read_line(&mut message)
        .expect("⛔️ Failed to read line.");

    let message = message.trim().replace("\"", "");

    repository.commit(
        Some("HEAD"),
        &commit_sig,
        &commit_sig,
        &message,
        &tree,
        &[&parent_commit]
    ).map_err(|err| GitError::CommitFailed(err.to_string()))?;

    Ok(())
}

fn push(repository: &Repository) -> Result<(), GitError> {
    let mut remote = repository.find_remote("origin").map_err(|_| GitError::RemoteNotFound)?;
    let head = repository.head().map_err(|_| GitError::HeadNotFound)?;
    let branch_name = head.shorthand().ok_or(GitError::HeadNotFound)?;

    let ref_spec = format!("refs/heads/{}:refs/heads/{}", branch_name, branch_name);

    let mut callbacks = RemoteCallbacks::new();
    callbacks.credentials(|url, username_from_url, allowed_types| {
       if allowed_types.contains(CredentialType::SSH_KEY) {
           let user = username_from_url.unwrap_or("git");
           return Cred::ssh_key_from_agent(user);
       };

        if allowed_types.contains(CredentialType::USER_PASS_PLAINTEXT) {
            if let Ok(config) = repository.config() {
                return Cred::credential_helper(&config, url, username_from_url);
            }
        };

        if allowed_types.contains(CredentialType::DEFAULT) {
            return Cred::default();
        }

        Err(git2::Error::from_str("No supported credential types were requested."))
    });

    let mut push_options = PushOptions::new();
    push_options.remote_callbacks(callbacks);

    remote.push(&[ref_spec.as_str()], Some(&mut push_options)).map_err(|err| GitError::PushFailed(err.to_string()))?;

    Ok(())
}

pub fn publish(repository: &Repository) -> Result<bool, GitError>{
    let has_unstaged_changes = has_unstaged_changes(repository)?;
    if !has_unstaged_changes {
        println!("⚠️ There are no changes made that need to be published.");
        return Ok(false);
    }

    let oid = add_all(repository)?;
    println!("✅ All files have been added to the staging area.");

    commit(repository, oid)?;
    println!("✅ All changes have been committed.");

    push(repository)?;
    println!("✅ All changes have been pushed to the remote repository.");

    Ok(true)
}