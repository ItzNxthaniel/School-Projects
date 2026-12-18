// Nathaniel C. Moratto
// Week of 9/26
// Putting it all together.

mod file;
mod menu;

// Retrieve a file path from command line input. ✅
// Validate the file and read the contents. ✅
// Use the contents in an object or collection of objects. ✅
// Use at least one enum. ✅
// Use at least one generic. ✅
// Use proper error handling. ✅
// Write content to a file. ✅
use crate::file::LocalFile;
use putting_it_together1::validate_args;
use std::{env, process};

fn main() {
    let args = match validate_args(env::args().collect::<Vec<String>>()) {
        Ok(args) => args,
        Err(err) => {
            eprintln!("Error: {}", err);
            return;
        }
    };

    let mut file: LocalFile = LocalFile::build(&args).unwrap_or_else(|err| {
        eprintln!("Error opening file: {}", err);
        process::exit(1);
    });

    println!("{}", file.path);
    file.print_lines();

    println!("I'm going to edit a random line now.");
    let line_number = file.edit_random_line();

    match file.save() {
        Ok(_) => println!("Line {line_number} edited, and file saved."),
        Err(err) => eprintln!("Error saving file: {}", err),
    }

    // Next step, that is going to require knowledge on PartialEq and all that jazz.
    /*let mut current_category = MenuCategory::MainMenu;
    loop {
        let menu = Menu::new(current_category);
        let selection = menu.get_selection();
        let action =
    }*/
}
