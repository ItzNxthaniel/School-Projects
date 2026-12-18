use std::fs;
use std::str::Lines;
use rand::Rng;

pub struct LocalFile {
    pub path: String,
    pub file_name: String,
    pub contents: String
}

impl LocalFile {
    pub fn build(args: &Vec<String>) -> Result<LocalFile, &'static str> {
        let file_content = match fs::read_to_string(args[1].clone()) {
            Ok(file) => file,
            Err(_) => return Err("File not found")
        };

        Ok(LocalFile {
            path: args[1].clone(),
            file_name: args[1].clone().split("/").last().unwrap().to_string(),
            contents: file_content
        })
    }

    // Helper function to get the lines of the file.
    pub fn lines(&'_ self) -> Lines<'_> {
        self.contents.lines()
    }

    pub fn print_lines(&'_ self) {
        for n in 0..self.lines().count() {
            println!("{}    {}", n + 1, self.lines().nth(n).unwrap());
        }
    }

    pub fn edit_random_line(&mut self) -> usize {
        let random_line_n = rand::rng().random_range(0..=self.lines().count()-1);

        let mut lines: Vec<String> = self.lines().map(|line| line.to_string()).collect();
        lines[random_line_n] = String::from("This is your new edited line!");
        self.contents = lines.join("\n");

        random_line_n
    }

    pub fn save(&self) -> Result<(), std::io::Error>{
        fs::write(&self.path, &self.contents)
    }
}