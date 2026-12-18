use std::env::Args;

pub struct GitArgs {
    is_publish: bool,
    file: Option<String>
}

pub fn is_publish(mut args: Args) -> bool {
    match args.nth(1) {
        Some(arg) => arg == "--publish" || arg == "-p" ,
        None => false
    }
}

pub fn parse_args(mut args: Args) -> GitArgs {
    let is_publish = args
        .any(|x| x.to_lowercase() == "--publish" || x.to_lowercase() == "-p");

    GitArgs { is_publish, file: None }
}