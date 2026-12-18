// Nathaniel C. Moratto
// CISC-250
// April 2nd, 2026

use std::env::Args;
use git2::Repository;
use crate::objects::GitError;
mod handles;
mod objects;

fn is_publish(mut args: Args) -> bool {
    match args.nth(1) {
        Some(arg) => arg == "--publish" || arg == "-p" ,
        None => false
    }
}

fn handle_error(git_error: GitError) -> ! {
    eprintln!("⛔️ {}", git_error);
    std::process::exit(1);
}

fn main() {
    let is_publish = is_publish(std::env::args());

    if is_publish {
        let repository = match Repository::open(".") {
            Ok(repo) => repo,
            Err(_) => handle_error(GitError::NotARepo),
        };

        match handles::publish::publish(&repository) {
            Ok(true) => {
                println!("🏁 All changes have been published.");
                std::process::exit(0);
            },
            Ok(false) => std::process::exit(1),
            Err(err) => handle_error(err),
        }
    } else {
        let repository = match handles::workflow::init_repo() {
            Ok(repo) => repo,
            Err(err) => handle_error(err),
        };

        let branch = match handles::workflow::create_branch(&repository) {
            Ok(branch) => branch,
            Err(err) => handle_error(err)
        };

        if let Err(err) = handles::workflow::switch_branch(&repository, branch) { handle_error(err) }
        println!("🏁 Development environment w/ git has been setup.");
        std::process::exit(0);
    }
}
