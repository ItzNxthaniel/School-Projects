# Nathaniel C. Moratto
# SQL Class - Main Code

from configparser import ConfigParser, RawConfigParser
from src.handlers.DatabaseHandler import DatabaseHandler

def handleGetAllStudents(dbHandler):
    """
    Gets all students in the database through the DBHandler. Returns a list of students or none, then returns the user to the main menu.

    :param dbHandler: The DB Handler instance.
    """
    enrolled_students = dbHandler.getAllStudents()

    if len(enrolled_students) > 0:
        print("\n\n".join(map(str, enrolled_students)))
    else:
        print("There are no students.")

    mainMenu(dbHandler)

def handleGetStudent(dbHandler):
    """
    Gets the specified student through the DBHandler. Returns the student, or none, and then returns the user to the main menu.

    :param dbHandler: The DB Handler instance.
    """
    user_input = int(input("\nPlease enter the ID of the student you would like to fetch: "))

    while user_input < 1:
        user_input = int(input("User input, should be at least 1, try again: "))

    fetched_student = dbHandler.getStudentById(user_input)
    if fetched_student:
        print(fetched_student)
    else:
        print("No student by that ID.")

    mainMenu(dbHandler)

def handleDeleteStudent(dbHandler):
    """
    Deletes the specified student through the DBHandler. Returns a result status, and then returns the user to the main menu.

    :param dbHandler: The DB Handler instance.
    """
    user_input = int(input("\nPlease enter the ID of the student you would like to delete: "))

    while user_input < 1:
        user_input = int(input("User input, should be at least 1, try again: "))

    is_successful = dbHandler.deleteStudentById(user_input)
    if is_successful:
        print("User was deleted successfully.")
    else:
        print("User was not deleted, the user most likely doesn't exist.")

    mainMenu(dbHandler)

def mainMenu(dbHandler):
    """
    Main menu of the program, that prompts the user with choices, and calls functions depending on their input.

    :param dbHandler: The DB Handler instance.
    """
    print("\nPlease select one of the following options:")
    print("\t[1]: Get all students.")
    print("\t[2]: Get a specific student.")
    print("\t[3]: Delete a student.")
    print("\t[4]: Quit")

    user_input = int(input("Select a choice from above: "))
    while user_input < 1 or user_input > 4:
        user_input = int(input("That is invalid, please try again: "))

    match user_input:
        case 1:
            handleGetAllStudents(dbHandler)
        case 2:
            handleGetStudent(dbHandler)
        case 3:
            handleDeleteStudent(dbHandler)
        case 4:
            return

def main():
    """
    Creates a config parser, a DB Handler, gets all students, and prints the response.
    :return None:
    """
    config_parser: RawConfigParser = ConfigParser()
    config_parser.read("../env/config.ini")

    dbHandler = DatabaseHandler(config_parser, "university")

    print("Hello! Welcome to the University DB Management System!")
    mainMenu(dbHandler)

if __name__ == "__main__":
    main()