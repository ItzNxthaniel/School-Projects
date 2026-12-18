use crate::commands::*;
use crate::objects::helper_error::HelperError;
use git2::{Cred, CredentialType, Oid, RemoteCallbacks};
use std::cell::Cell;
use std::collections::HashMap;

pub struct CommandHandler {
    pub commands: HashMap<String, Box<dyn command::Command>>,
    pub tree_oid: Cell<Option<Oid>>
}

impl CommandHandler {
    pub fn new() -> CommandHandler {
        let mut command_handler = CommandHandler {
            commands: HashMap::new(),
            tree_oid: Cell::new(None)
        };

        command_handler.register_command(Box::new(add_all::AddAllCommand));
        command_handler.register_command(Box::new(commit::CommitCommand));
        command_handler.register_command(Box::new(help::HelpCommand));
        command_handler.register_command(Box::new(pack::PackCommand));
        command_handler.register_command(Box::new(publish::PublishCommand));
        command_handler.register_command(Box::new(pull::PullCommand));
        command_handler.register_command(Box::new(push::PushCommand));
        command_handler.register_command(Box::new(setup::SetupCommand));

        command_handler
    }

    fn register_command(&mut self, command: Box<dyn command::Command>) {
        self.commands.insert(command.name(), command);
    }

    pub fn execute_command(&mut self, req_command: String, args: Vec<String>) -> Result<(), HelperError> {
        let command = self.commands.iter()
            .find(|(_, command)| command.alias().contains(&req_command));

        match command {
            Some((_, command)) => command.execute(self, args),
            None => Err(HelperError::InvalidCommand(req_command))
        }
    }

    pub fn set_tree_oid(&self, oid: Oid) {
        self.tree_oid.set(Some(oid));
    }

    pub fn flush_tree_oid(&mut self) {
        self.tree_oid.set(None);
    }

    pub fn generate_callbacks() -> RemoteCallbacks<'static> {
        let mut callbacks = RemoteCallbacks::new();

        callbacks.credentials(|url, username_from_url, allowed_types| {
            if allowed_types.contains(CredentialType::SSH_KEY) {
                let user = username_from_url.unwrap_or("git");
                return Cred::ssh_key_from_agent(user);
            };

            if allowed_types.contains(CredentialType::USER_PASS_PLAINTEXT)
                && let Ok(config) = git2::Config::open_default() {
                    return Cred::credential_helper(&config, url, username_from_url);
            };

            if allowed_types.contains(CredentialType::DEFAULT) {
                return Cred::default();
            }

            Err(git2::Error::from_str("No supported credential types were requested."))
        });

        callbacks
    }
}