use crate::commands::command::Command;
use crate::handles::command_handle::CommandHandler;
use crate::objects::helper_error::HelperError;
use crate::objects::util::Util;
use git2::Oid;
use std::fs;

pub struct PackCommand;

impl Command for PackCommand {
    fn name(&self) -> String {
        String::from("Pack")
    }

    fn alias(&self) -> Vec<String> {
        Vec::from([String::from("pack"), String::from("pa")])
    }

    fn short_description(&self) -> String {
        String::from("Compresses all objects of the repository into a single pack file.")
    }

    fn usage(&self) -> String {
        String::from("git helper pack [path]")
    }

    fn manual(&self) -> String {
        todo!()
    }

    fn execute(&self, _: &CommandHandler, args: Vec<String>) -> Result<(), HelperError> {
        // We get the repository from the first argument or use the current directory.
        let repository = Util::get_repo(args.first())?;

        // Create the pack builder and error if it fails.
        let mut pack_builder = repository.packbuilder()
            .map_err(|err| HelperError::GitError(err.to_string()))?;

        let git_path = repository.path();

        // Get the objects directory of the repository.
        let object_dirs = fs::read_dir(git_path.join("objects"))
            .map_err(|_| HelperError::CommandError(
                self.name(),
                String::from("Failed to read objects directory.")
            ))?;

        for object_dir in object_dirs {
            if object_dir.is_err() { continue; }

            // Safely unwrap because we checked for an error.
            let object_dir = object_dir.unwrap();
            let oid_prefix = object_dir.file_name();

            // If the prefix is not 2 characters (pack or info), then we continue.
            if oid_prefix.len() != 2 { continue; }

            // Get each object file in the object directory.
            let object_files = fs::read_dir(object_dir.path())
                .map_err(|_| HelperError::CommandError(
                    self.name(),
                    format!("Failed to read objects directory: {}",
                            object_dir.path().to_str().unwrap_or(""))
                ))?;

            // Iterate through each object file.
            for object_file in object_files {
                if object_file.is_err() { continue; }

                // Safely unwrap because we checked for an error.
                let object_file = object_file.unwrap();
                let oid_suffix = object_file.file_name();

                // Create the oid based on the previously defined prefix and suffix.
                let oid = Oid::from_str(format!("{}{}",
                                                oid_prefix.to_string_lossy(),
                                                oid_suffix.to_string_lossy()).as_str()
                );
                if oid.is_err() { continue; }

                // Insert the object into the pack builder.
                pack_builder.insert_object(oid.unwrap(), None)
                    .map_err(|err| HelperError::GitError(err.to_string()))?;
            }
        }

        let pack_path = git_path.join("objects").join("pack");

        // Write the pack to the previously defined path and return an error if it fails.
        pack_builder.write(pack_path.as_path(), 0)
            .map_err(|err| HelperError::GitError(err.to_string()))?;

        let pack_name = pack_builder.name().unwrap_or("unknown");

        println!("🏁 Packing is complete.\n   Pack Hash: {}", pack_name);
        Ok(())
    }
}
