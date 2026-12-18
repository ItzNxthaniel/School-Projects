# Nathaniel C. Moratto
# April 7th, 2025
# Student Class - DB Representation

import re

class Student:
    """
    Student class representing a Student in the database.

    Attributes
    ----------
    id : int
        Unique Student ID
    first_name : str
        Student's first name
    last_name : str
        Student's last name
    address : str
        Student's Street Address
    city : str
        Student's home City
    state : str
        Student's home State
    zipcode : str
        Student's home ZipCode
    birthday : datetime
        Student's birthday
    ssn : str
        Student's SSN
    """
    def __init__(
            self,
            id,
            first_name,
            last_name,
            address,
            city,
            state,
            zipcode,
            birthday,
            ssn
    ):
        """
        Initialization for Student
        :param id: Unique Student ID
        :param first_name: Student's first name
        :param last_name: Student's last name
        :param address: Student's Street Address
        :param city: Student's home City
        :param state: Student's home State
        :param zipcode: Student's home ZipCode
        :param birthday: Student's birthday
        :param ssn: Student's SSN
        """
        self.id = id
        self.first_name = first_name
        self.last_name = last_name
        self.address = address
        self.city = city
        self.state = state
        self.zipcode = zipcode
        self.birthday = birthday
        self.ssn = ssn

    def __repr__(self):
        """
        Programmer-friendly representation of this class.
        DANGER: DO NOT USE IN PRODUCTION, SHOWS FULL-SSN.

        :return: String representation of Student Class.
        """
        return (f"Student(id: {self.id}, "
                f"name: {self.first_name} {self.last_name}, "
                f"address: {self.address}, {self.city} {self.state} USA {self.zipcode}, "
                f"birthday: {self.birthday}, "
                f"ssn: {self.ssn})")

    def __str__(self):
        """
        User-Friendly string representing the Student.

        :return:
        """
        filtered_ssn = "N/A"
        if self.ssn:
            filtered_ssn = re.sub("\\d+-\\d+", "***-***", self.ssn)

        final_string = f"Student #{self.id}"
        final_string += f"\n\tName: {self.first_name} {self.last_name}"
        final_string += f"\n\tAddress: {self.address}"
        final_string += f"\n\t\t{self.city}, {self.state}"
        final_string += f"\n\t\tUSA {self.zipcode}"
        final_string += f"\n\tBirthday: {self.birthday.strftime("%B %D, %Y")}"
        final_string += f"\n\tStudent SSN: {filtered_ssn}"
        return final_string