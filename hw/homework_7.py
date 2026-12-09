# 1. Створити базовий клас Person
# Атрибути:
# ім'я;
# прізвище;
# вік;
# email.
# Передбачити валідацію даних. При отриманні не валідних значень збуджувати відповідне виключення з відповідним повідомленням.
import re, copy
class AgeDescriptor:
    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"

    def __get__(self, obj, objtype=None):
        return getattr(obj, self.private_name)
    def __set__(self, obj, value):
        if not isinstance(value, int) or not (16 <= value <= 100):
            raise ValueError("Age must be between 16 and 100")
        setattr(obj, self.private_name, value)

class EmailDescriptor:
    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"
    def __get__(self, obj, objtype=None):
        return getattr(obj, self.private_name)
    def __set__(self, obj, value):
        if not isinstance(value, str):
            raise TypeError("Email must be a string")
        if not re.fullmatch(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$", value):
            raise ValueError("Email address is invalid")
        setattr(obj, self.private_name, value)

class AverageGradeDescriptor:
    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"
    def __get__(self, obj, objtype=None):
        return getattr(obj, self.private_name)
    def __set__(self, instance, value):
        if not isinstance(value, (int, float)) or not (0 <= value <= 100):
            raise ValueError("Average grade must be between 0 and 100")
        setattr(instance, self.private_name, float(value))

class SalaryDescriptor:
    def __set_name__(self, owner, name):
        self.private_name = f"_{name}"
    def __get__(self, obj, objtype=None):
        return getattr(obj, self.private_name)
    def __set__(self, instance, value):
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Salary must be greater than 0")
        setattr(instance, self.private_name, float(value))

class Person:
    age = AgeDescriptor()
    email = EmailDescriptor()
    def __init__(self, name, surname, age, email):
        self.name = name
        self.surname = surname
        self.age = age
        self.email = email
    @property
    def name(self):
        return self._name
    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("First name cannot be empty")
        self._name = value
    @property
    def surname(self):
        return self._surname
    @surname.setter
    def surname(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Surname cannot be empty")
        self._surname = value

    def __str__(self):
        return f"Name: {self.name}; Surname: {self.surname}; Age: {self.age}; Email: {self.email}"
# Student
# номер групи;
# список курсів;
# середній бал.
class Student(Person):
    average_grade = AverageGradeDescriptor()
    def __init__(self, name, surname, age, email, group, courses, average_grade):
        super().__init__(name, surname, age, email)
        self.group = group
        self.courses = courses
        self.average_grade = average_grade

    @property
    def group(self):
        return self._group
    @group.setter
    def group(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Group must be a string and cannot be empty")
        self._group = value
    @property
    def courses(self):
        return self._courses
    @courses.setter
    def courses(self, value):
        if isinstance(value, str):
            if not value.strip():
                raise ValueError("Course cannot be empty")
            self._courses = [value]

        elif isinstance(value, list):
            if len(value) ==  0:
                raise ValueError("Course must not be empty")
            self._courses = value
        else:
            raise TypeError("Course must be a string or list")

    def __str__(self):
        return f"Object is student. Name: {self.name}; Surname: {self.surname}; Age: {self.age}; Email: {self.email}, Average grade: {self.average_grade}; Group: {self.group}, Courses: {self.courses}"
    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return other.average_grade == self.average_grade
    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade < other.average_grade
    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade > other.average_grade
    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade <= other.average_grade
    def __ge__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade >= other.average_grade
# Teacher
# спеціалізація;
# досвід роботи;
# погодинна ставка.
class Teacher(Person):
    salary = SalaryDescriptor()
    def __init__(self, name, surname, age, email, specialisation, experience, salary):
        super().__init__(name, surname, age, email)
        self.specialisation = specialisation
        self.experience = experience
        self.salary = salary
    @property
    def specialisation(self):
        return self._specialisation
    @specialisation.setter
    def specialisation(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Specialisation must be a string and cannot be empty")
        self._specialisation = value
    @property
    def experience(self):
        return self._experience
    @experience.setter
    def experience(self, value):
        if not isinstance(value, int) or value < 0:
            raise ValueError("Experience must be greater than 0")
        self._experience = value
    def __str__(self):
        return f"Object is Teacher. Name: {self.name}; Surname: {self.surname}; Age: {self.age}; Email: {self.email}; Specialisation: {self.specialisation}; Experience: {self.experience}; Salary: {self.salary}"
    def __eq__(self, other):
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.experience == other.experience
    def __lt__(self, other):
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.experience < other.experience
    def __gt__(self, other):
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.experience > other.experience
    def __le__(self, other):
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.experience <= other.experience
    def __ge__(self, other):
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.experience >= other.experience

# Administrator
# посада;
# рівень доступу.
class Administrator(Person):
    def __init__(self, name, surname, age, email, role, access):
        super().__init__(name, surname, age, email)
        self.role = role
        self.access = access
    @property
    def role(self):
        return self._role
    @role.setter
    def role(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Role must be string and cannot be empty")
        self._role = value
    @property
    def access(self):
        return self._access
    @access.setter
    def access(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Access must be string and cannot be empty")
        self._access = value
    def __str__(self):
        return f"Object is Admin. Name: {self.name}; Surname: {self.surname}; Age: {self.age}; Email: {self.email}; Role: {self.role}, Access: {self._access}"

# 5. Реалізувати Prototype
# Створити можливість клонування:
#
# навчальних груп;
# шаблонів курсів;
# навчальних планів.
# Переконатися, що копії незалежні від оригіналів.
class Prototype:
    def clone(self):
        return copy.deepcopy(self)

class StudyGroup(Prototype):
    def __init__(self, group_name: str, students: list, teacher=None):
        self.group_name = group_name
        self.students = students
        self.teacher = teacher
    def __str__(self):
        return f"StudyGroup(name={self.group_name}, students_count={len(self.students)}, teacher={self.teacher.name if self.teacher else None})"


class CourseTemplate(Prototype):
    def __init__(self, title: str, modules: list, hours: int):
        self.title = title
        self.modules = modules
        self.hours = hours
    def __str__(self):
        return f"CourseTemplate(title={self.title}, hours={self.hours}, modules={self.modules})"

class Curriculum(Prototype):
    def __init__(self, title: str, year: int, courses: list):
        self.title = title
        self.year = year
        self.courses = courses
    def __str__(self):
        return f"Curriculum(title={self.title}, year={self.year}, courses_count={len(self.courses)})"

# 6. Тестування
# При тестуванні використовувати обробку відповідних виключень котрі будуть виникати при отриманні не валідних значень.
def check_valid(class_name, attr_name, actual, expected):
    if actual == expected:
        print(f"[OK] Test for class '{class_name}' on attribute '{attr_name}' passed successfully. "
              f"Expected: {expected!r}, got: {actual!r}")
    else:
        print(f"[FAIL] Test for class '{class_name}' on attribute '{attr_name}' FAILED! "
              f"Expected: {expected!r}, got: {actual!r}")


def check_invalid(class_name, attr_name, action, expected_exc):#тут я буду записувати лямбду в параметр action і потім запускати через action()
    try:
        action()#запускаю лямбду
    except expected_exc as e:
        print(f"[OK] Test for class '{class_name}' on attribute '{attr_name}' passed successfully. "
              f"Expected exception: {expected_exc.__name__}, got: {type(e).__name__} ({e})")
    except Exception as e:
        print(f"[FAIL] Test for class '{class_name}' on attribute '{attr_name}' FAILED! "
              f"Expected exception: {expected_exc.__name__}, got: {type(e).__name__} ({e})")
    else:
        print(f"[FAIL] Test for class '{class_name}' on attribute '{attr_name}' FAILED! "
              f"Expected exception: {expected_exc.__name__}, but no exception was raised!")


if __name__ == "__main__":
    print(" TESTING " *30)
    s1 = Student("Oleh", "Petrov", 20, "oleh@test.com", "CS-101", ["Python", "Math"], 88.5)
    s2 = Student("Anna", "Ivanova", 21, "anna@test.com", "CS-101", "Python", 95)
    t1 = Teacher("Ivan", "Sydorov", 40, "ivan@test.com", "Python", 10, 500)
    t2 = Teacher("Maria", "Koval", 35, "maria@test.com", "Design", 5, 450)
    admin = Administrator("Dmytro", "Bondar", 30, "admin@test.com", "Dean", "Full")

    check_valid("Student", "name", s1.name, "Oleh")
    check_valid("Student", "age", s1.age, 20)
    check_valid("Student", "courses (string converted to list)", s2.courses, ["Python"])
    check_valid("Student", "average_grade", s1.average_grade, 88.5)
    check_valid("Teacher", "experience", t1.experience, 10)
    check_valid("Teacher", "salary", t1.salary, 500.0)
    check_valid("Administrator", "role", admin.role, "Dean")

    print("\n\n\nTESTING MAGIC COMPARISON METHODS---------------------------------------------------------------")
    check_valid("Student", "comparison s2 > s1", s2 > s1, True)
    check_valid("Student", "comparison s1 == s2", s1 == s2, False)
    check_valid("Teacher", "comparison t1 > t2", t1 > t2, True)
    check_valid("Teacher", "comparison t2 >= t1", t2 >= t1, False)

    print("\n\n\nTESTING INVALID VALUES--------------------------------------------------------------------")
    # Person
    check_invalid("Person", "name (empty)", lambda: Person("", "Petrov", 20, "test@mail.com"), ValueError)
    check_invalid("Person", "surname (whitespace)", lambda: Person("Oleh", "   ", 20, "test@mail.com"), ValueError)
    check_invalid("Person", "age (< 16)", lambda: Person("Oleh", "Петров", 14, "test@mail.com"), ValueError)
    check_invalid("Person", "age (> 100)", lambda: Person("Oleh", "Petrov", 105, "test@mail.com"), ValueError)
    check_invalid("Person", "email (not a string)", lambda: Person("Oleh", "Petrov", 20, 12345), TypeError)
    check_invalid("Person", "email (missing @)", lambda: Person("Oleh", "Petrov", 20, "bad-email.com"), ValueError)

    # Student
    check_invalid("Student", "group (empty)", lambda: Student("Oleh", "Petrov", 20, "o@t.com", "", ["Python"], 80), ValueError)
    check_invalid("Student", "courses (empty list)", lambda: Student("Oleh", "Petrov", 20, "o@t.com", "A1", [], 80), ValueError)
    check_invalid("Student", "courses (integer)", lambda: Student("Oleh", "Petrov", 20, "o@t.com", "A1", 123, 80), TypeError)
    check_invalid("Student", "average_grade (> 100)", lambda: Student("Oleh", "Petrov", 20, "o@t.com", "A1", ["Python"], 101), ValueError)
    check_invalid("Student", "average_grade (< 0)", lambda: Student("Oleh", "Petrov", 20, "o@t.com", "A1", ["Python"], -5), ValueError)

    # Teacher
    check_invalid("Teacher", "specialisation (empty)", lambda: Teacher("Ivan", "Sydorov", 40, "i@t.com", "", 5, 300), ValueError)
    check_invalid("Teacher", "experience (< 0)", lambda: Teacher("Ivan", "Sydorov", 40, "i@t.com", "IT", -2, 300), ValueError)
    check_invalid("Teacher", "salary (<= 0)", lambda: Teacher("Ivan", "Sydorov", 40, "i@t.com", "IT", 5, 0), ValueError)

    # Administrator
    check_invalid("Administrator", "role (empty)", lambda: Administrator("Dmytro", "Bondar", 30, "a@t.com", "", "Full"), ValueError)
    check_invalid("Administrator", "access (whitespace)", lambda: Administrator("Dmytro", "Bondar", 30, "a@t.com", "Admin", "   "), ValueError)

    print("\n\n\nTESTING PROTOTYPE PATTERN (CLONE INDEPENDENCE)-----------------------------------------------------------------")
    # CourseTemplate
    course_orig = CourseTemplate("Python Pro", ["OOP", "Patterns"], 40)
    course_clone = course_orig.clone()
    course_clone.modules.append("Asyncio")
    check_valid("CourseTemplate", "original modules unchanged after clone edit", course_orig.modules, ["OOP", "Patterns"])

    # StudyGroup
    group_orig = StudyGroup("Group-A", [s1], t1)
    group_clone = group_orig.clone()
    group_clone.students.append(s2)
    check_valid("StudyGroup", "original students count unchanged after clone edit", len(group_orig.students), 1)

    # Curriculum
    curr_orig = Curriculum("Backend 2026", 2026, [course_orig])
    curr_clone = curr_orig.clone()
    curr_clone.courses.append(course_clone)
    check_valid("Curriculum", "original courses count unchanged after clone edit", len(curr_orig.courses), 1)
