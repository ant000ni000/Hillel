# Розробити невелику об'єктноорієнтовану систему для управління навчальним центром.
#
#
# 1. Створити базовий клас Person
# Атрибути:
#
# ім'я;
# прізвище;
# вік;
# email.
# Передбачити валідацію даних. При отриманні не валідних значень збуджувати відповідне виключення з відповідним повідомленням.
class Person:
    def __init__(self, name, surname, age, email):
        self.name = name
        self.surname = surname
        self.age = age
        self.email = email
    @property
    def first_name(self):
        return self.name
    @first_name.setter
    def first_name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise TypeError("First name cannot be empty")
        self._name = value
    @property
    def surname(self):
        return self.surname
    @surname.setter
    def surname(self, value):
        if not isinstance(value, str) or not value.strip():
            raise TypeError("Surname cannot be empty")
        self._surname = value
    @property
    def age(self):
        return self._age
    @age.setter
    def age(self, value):
        if not isinstance(value, int) or not (16 <= value <= 100):
            raise TypeError("Age must be between 16 and 100")
        self._age = value
    @property
    def email(self):
        return self._email
    @email.setter
    def email(self, value):
        if not isinstance(value, str) or not value.strip():
            raise TypeError("Email cannot be empty")
        if "@" not in value:
            raise TypeError("Email address cannot be empty")
        self._email = value

    def __str__(self):
        return f"Name: {self.name}; Surname: {self.surname}; Age: {self.age}; Email: {self.email}"


# 2. Створити дочірні класи
# Student
#
# номер групи;
# список курсів;
# середній бал.
class Student(Person):
    def __init__(self, name, surname, age, email, group, courses, average_grade):
        super().__init__(name, surname, age, email)
        self.group = group
        self.courses = courses
        self.average_grade = average_grade
    @property
    def average_grade(self):
        return self._average_grade
    @average_grade.setter
    def average_grade(self, value):
        if not isinstance(value, (int,float)) or not (0 <= value <= 100):
            raise TypeError("Average grade must be between 0 and 100")
        self._average_grade = float(value)
    def __str__(self):
        return f"Object is student. Name: {self.name}; Surname: {self.surname}; Age: {self.age}; Email: {self.email}, Average grade: {self.average_grade}; Group: {self.group}, Courses: {self.courses}"

# Teacher
#
# спеціалізація;
# досвід роботи;
# погодинна ставка.
class Teacher(Person):
    def __init__(self, name, surname, age, email, specialisation, experience, salary):
        super().__init__(name, surname, age, email)
        self.specialisation = specialisation
        self.experience = experience
        self.salary = salary
    @property
    def experience(self):
        return self._experience
    @experience.setter
    def experience(self, value):
        if not isinstance(value, int) or value < 0:
            raise TypeError("Experience must be greater than 0")
        self._experience = value
    @property
    def salary(self):
        return self._salary
    @salary.setter
    def salary(self, value):
        if not isinstance(value, (int, float)) or value <= 0:
            raise TypeError("Salary must be greater than 0")
        self._salary = float(value)
    
# Administrator
#
# посада;
# рівень доступу.
#
# 3. Реалізувати магічні методи
# Передбачити:
#
# зручне текстове представлення;
# порівняння студентів за середнім балом;
# порівняння викладачів за досвідом роботи.
#
# 4. Використати дескриптори
# Реалізувати валідацію:
#
# віку;
# email;
# середнього бала;
# погодинної ставки.
# При отриманні не валідних значень збуджувати відповідне виключення з відповідним повідомленням.
#
#
# 5. Реалізувати Prototype
# Створити можливість клонування:
#
# навчальних груп;
# шаблонів курсів;
# навчальних планів.
# Переконатися, що копії незалежні від оригіналів.
#
#
# 6. Тестування
# При тестуванні використовувати обробку відповідних виключень котрі будуть виникати при отриманні не валідних значень.
