from configparser import RawConfigParser
from mysql.connector import MySQLConnection, errorcode, Error
from mysql.connector.cursor import MySQLCursor
from src.objects.Student import Student

class DatabaseHandler:
    """
    Handler dedicated to DB Connection & Getting Content.

    Attributes
    ----------
    profile : str
        String representing what Section to use in the config.ini
    config : list[str]
        Config list parsed by ConfigParser
    database_connection : MySQLConnection
        The MYSQL Database Connection
    database_cursor : MySQLCursor
        The MYSQL Database Cursor to execute statements
    """
    def __init__(self, config, profile):
        """
        Initialization function for the DatabaseHandler Class

        :param profile: String representing what profile to use in the Config.
        :param config: Config parsed from ConfigParser
        """
        self.profile: str = profile
        self.config: RawConfigParser = config

        self.database_connection: MySQLConnection
        self.database_cursor: MySQLCursor

        result: tuple[MySQLConnection, MySQLCursor] = self.connectToDatabase()
        if result is not None:
            self.database_connection, self.database_cursor = result
        else:
            self.database_connection, self.database_cursor = None, None

    def connectToDatabase(self) -> tuple[MySQLConnection, MySQLCursor] | None:
        """
        Attempts a connection to the DB.

        :exception errorcode.ER_ACCESS_DENIED_ERROR: Username/Password is incorrect.
        :exception errorcode.ER_BAD_DB_ERROR: Bad DB requested.
        :exception Error: Caught error, but undocumented.
        :return: (MySQLConnection, MySQLCursor)
        """
        try:
            cnx: MySQLConnection = MySQLConnection(
                user     = self.config.get(self.profile, "user",
                                           fallback = self.config.get("DEFAULT", "user", fallback="root")),
                passwd   = self.config.get(self.profile, "passwd",
                                           fallback = self.config.get("DEFAULT", "passwd", fallback="")),
                host     = self.config.get(self.profile, "host",
                                           fallback = self.config.get("DEFAULT", "host", fallback="localhost")),
                port     = self.config.get(self.profile, "port",
                                           fallback = self.config.get("DEFAULT", "port", fallback="3306")),
                database = self.config.get(self.profile, "database")
            )

            return cnx, cnx.cursor()
        except Error as err:
            if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
                print("Something is wrong with your Username or Password.")
            elif err.errno == errorcode.ER_BAD_DB_ERROR:
                print("Something is wrong with your Database")
            else:
                print(f"There was an unspecified error with the Database, {err.msg}")

            return None
        except:
            print(f"There was an undocumented error")
            return None

    def getAllStudents(self) -> list[Student]:
        """
        Fetches all students and returns a list of Students

        :return list[Student]: A list of students
        """
        # Execute and select all students in the database.
        self.database_cursor.execute("SELECT * FROM students")

        # Fetch and cast to a list.
        fetched_students = self.database_cursor.fetchall()

        # Return a list of all the students which we populate with a list comprehension.
        return [
            Student(
                student[0], student[1], student[2], student[3], student[4],
                student[5], student[6], student[7], student[8]
            ) for student in fetched_students
        ]

    def getStudentById(self, student_id) -> Student | None:
        """
        Fetches a specific user with a specific ID.

        :param student_id: The ID of the student to fetch.
        :return Student | None: A student or none.
        """
        self.database_cursor.execute("SELECT * FROM students WHERE student_id = %s", (student_id,))

        student = self.database_cursor.fetchone()
        if student:
            return Student(
                student[0], student[1], student[2], student[3], student[4],
                student[5], student[6], student[7], student[8]
            )
        else:
            return None

    def deleteStudentById(self, student_id) -> bool:
        """
        Deletes a student based on the supplied ID.

        :param student_id: The ID of the student to be deleted.
        :return bool: Whether it was deleted successfully.
        """
        self.database_cursor.execute("DELETE FROM students_enroll_in_courses WHERE student_id = %s", (student_id,))
        self.database_cursor.execute("DELETE FROM students WHERE student_id = %s", (student_id,))
        self.database_connection.commit()

        if self.database_cursor.rowcount >= 1:
            return True
        else:
            return False