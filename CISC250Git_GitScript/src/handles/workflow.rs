// Nathaniel C. Moratto
// CISC-250
// April 2nd, 2026

// Workflow for Assignment 7:
// Clone Git Repo. ✅
// Confirm a remote link. ✅
// Create a working branch. ✅
// Switch to a working branch. ✅
// Add all Files, Commit and Push Changes. (Publish.rs)

use std::path::Path;
use git2::{Branch, Repository};
use git2::build::CheckoutBuilder;
use crate::objects::GitError;

pub fn init_repo() -> Result<Repository, GitError> {
    let mut input = String::new();

    println!("Enter the URL of the remote repository: ");
    std::io::stdin()
        .read_line(&mut input)
        .expect("❌ Failed to read line");

    let url = input.replace("\"" , "").trim().to_string();
    let repo_name = url
        .rsplit('/')
        .next()
        .and_then(|s| s.strip_suffix(".git"))
        .ok_or(GitError::InvalidURL)?
        .to_string();

    println!("\n🔄 Cloning {} from {}", repo_name, url);
    let repository = Repository::clone(url.as_str(), repo_name)
        .map_err(|e| GitError::CloneFailed(e.to_string()))?;

    println!("✅ Successfully cloned repository to {}", repository.workdir().unwrap_or(Path::new("None")).display());
    repository.find_remote("origin").map_err(|_| GitError::RemoteNotFound)?;
    println!("✅ Remote origin confirmed.");

    Ok(repository)
}

pub fn create_branch(repository: &Repository) -> Result<Branch<'_>, GitError> {
    let head = repository.head().map_err(|_| GitError::HeadNotFound)?;
    let target_commit = head.peel_to_commit().map_err(|_| GitError::HeadCommitNotFound)?;

    match repository.branch("working_branch", &target_commit, false) {
        Ok(branch) => {
            println!("✅ The working branch was created successfully.");
            Ok(branch)
        },
        Err(err) => Err(GitError::BranchCreationFailed(err.to_string()))
    }
}

pub fn switch_branch(repository: &Repository, branch: Branch) -> Result<(), GitError> {
    let reference = branch.into_reference();
    let ref_name = match reference.name() {
        Some(name) => name,
        None => return Err(GitError::BranchSwitchFailed("Failed to get branch name.".to_string()))
    };

    repository.set_head(ref_name).map_err(|err| GitError::BranchSwitchFailed(err.to_string()))?;

    println!("✅ Successfully switched to the working branch.");

    let mut opts = CheckoutBuilder::new();
    opts.force();
    repository.checkout_head(Some(&mut opts)).map_err(|err| GitError::BranchSwitchFailed(err.to_string()))?;

    println!("✅ Successfully checked out the working branch.");

    Ok(())
}