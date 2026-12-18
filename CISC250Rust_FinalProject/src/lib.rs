fn fetch_program_name(first_arg: &String) -> String {
    match first_arg.split('/').last() {
        Some(name) => name.to_string(),
        None => "program".to_string()
    }
}

pub fn validate_args(args: Vec<String>) -> Result<Vec<String>, String> {
    let program_name: String = fetch_program_name(&args[0]);
    let command_usage: String = format!("usage: {} <file_path>", program_name);

    if args.len() != 2 {
        return Err(command_usage);
    }

    Ok(args)
}