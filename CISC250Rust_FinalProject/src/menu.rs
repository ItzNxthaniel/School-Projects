use std::{fmt, io};
use std::fmt::Formatter;
use std::io::Write;
use std::iter::FilterMap;
use crate::menu;

#[derive(Clone, Copy, PartialEq)]
pub enum MenuCategory {
    MainMenu,
    LineEditor
}

#[derive(Clone, Copy)]
pub enum MenuItem {
    GotoLineEditor,
    EditALine,
    ReturnToMainMenu,
    Exit,
}

pub enum MenuAction {
    SwitchTo(MenuCategory),
    EditLine,
    Exit,
    InvalidOption
}

pub struct MenuChoice {
    number: u8,
    name: &'static str,
    item: MenuItem,
}

pub struct Menu {
    title: &'static str,
    menu_category: MenuCategory,
    options: Vec<MenuChoice>,
}

impl MenuChoice {
    pub fn new(number: u8, name: &'static str, item: MenuItem) -> Self {
        Self { number, name, item }
    }
}

impl Menu {
    pub fn new(menu_category: MenuCategory) -> Self {
        let title = match menu_category {
            MenuCategory::MainMenu => "Main Menu:",
            MenuCategory::LineEditor => "Line Editor:",
        };

        let options = match menu_category {
            MenuCategory::MainMenu => vec![
                MenuChoice::new(1, "Goto Line Editor", MenuItem::GotoLineEditor),
                MenuChoice::new(2, "Exit", MenuItem::Exit),
            ],
            MenuCategory::LineEditor => vec![
                MenuChoice::new(1, "Edit a Line", MenuItem::EditALine),
                MenuChoice::new(2, "Return to Main Menu", MenuItem::ReturnToMainMenu),
                MenuChoice::new(3, "Exit", MenuItem::Exit),
            ]
        };

        Self { title, menu_category, options}
    }

    pub fn get_selection(&self) -> &MenuItem {
        print!("{}-> ", self);
        &self
            .options
            .get(get_valid_input(1, self.options.len()) - 1)
            .unwrap()
            .item
    }

    pub fn handle(&self, selection: &MenuItem) -> MenuAction {
        match self.menu_category {
            MenuCategory::MainMenu => self.handle_main_menu(selection),
            MenuCategory::LineEditor => self.handle_line_editor(selection)
        }
    }

    fn handle_main_menu(&self, selection: &MenuItem) -> MenuAction {
        match selection {
            MenuItem::GotoLineEditor => MenuAction::SwitchTo(MenuCategory::LineEditor),
            MenuItem::Exit => MenuAction::Exit,
            _ => MenuAction::InvalidOption
        }
    }

    fn handle_line_editor(&self, selection: &MenuItem) -> MenuAction {
        match selection {
            MenuItem::EditALine => MenuAction::EditLine,
            MenuItem::ReturnToMainMenu => MenuAction::SwitchTo(MenuCategory::MainMenu),
            MenuItem::Exit => MenuAction::Exit,
            _ => MenuAction::InvalidOption
        }
    }
}

impl fmt::Display for Menu {
    fn fmt(&self, f: &mut Formatter<'_>) -> fmt::Result {
        let mut options = String::new();
        for option in self.options.iter() {
            options.push_str(&format!("    {}: {}\n", option.number, option.name));
        }

        write!(f, "\n{}\n{}", self.title, options)
    }
}

fn get_valid_input(low: usize, high: usize) -> usize {
    io::stdout()
        .flush()
        .expect("Could not write to the console.");

    loop {
        let mut input = String::new();
        io::stdin()
            .read_line(&mut input)
            .expect("Could not read from the console.");

        let input = input.trim().parse::<usize>();
        if let Ok(input) = input && input >= low && input <= high {
            return input;
        }

        println!("Invalid input. Please enter a number between {} and {}.", low, high);
    }
}