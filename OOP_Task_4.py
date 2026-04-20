class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in lecturer.courses_attached and course in self.courses_in_progress:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def _get_average_grade(self):
        total_grades = 0
        count = 0
        for grades_list in self.grades.values():
            total_grades += sum(grades_list)
            count += len(grades_list)
        return total_grades / count if count > 0 else 0

    def __str__(self):
        avg_grade = self._get_average_grade()
        courses_in_prog_str = ', '.join(self.courses_in_progress)
        finished_courses_str = ', '.join(self.finished_courses)
        
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg_grade:.1f}\n"
                f"Курсы в процессе изучения: {courses_in_prog_str}\n"
                f"Завершенные курсы: {finished_courses_str}")

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._get_average_grade() < other._get_average_grade()

    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._get_average_grade() > other._get_average_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self._get_average_grade() == other._get_average_grade()

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def _get_average_grade(self):
        total_grades = 0
        count = 0
        for grades_list in self.grades.values():
            total_grades += sum(grades_list)
            count += len(grades_list)
        return total_grades / count if count > 0 else 0

    def __str__(self):
        avg_grade = self._get_average_grade()
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {avg_grade:.1f}")

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._get_average_grade() < other._get_average_grade()

    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._get_average_grade() > other._get_average_grade()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self._get_average_grade() == other._get_average_grade()

class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"

def avg_grade_all_students(student_list, course_name):
    total_sum = 0
    total_count = 0
    for student in student_list:
        if course_name in student.grades:
            total_sum += sum(student.grades[course_name])
            total_count += len(student.grades[course_name])
    
    if total_count == 0:
        return 0
    return total_sum / total_count

def avg_grade_all_lecturers(lecturer_list, course_name):
    total_sum = 0
    total_count = 0
    for lecturer in lecturer_list:
        if course_name in lecturer.grades:
            total_sum += sum(lecturer.grades[course_name])
            total_count += len(lecturer.grades[course_name])
            
    if total_count == 0:
        return 0
    return total_sum / total_count


student1 = Student('Иван', 'Иванов', 'М')
student1.courses_in_progress += ['Python', 'Git']
student1.finished_courses += ['Введение в программирование']

student2 = Student('Мария', 'Иванова', 'Ж')
student2.courses_in_progress += ['Python', 'Java']
student2.finished_courses += ['Введение в программирование']

lecturer1 = Lecturer('Павел', 'Петров')
lecturer1.courses_attached += ['Python']

lecturer2 = Lecturer('Кирилл', 'Кириллов')
lecturer2.courses_attached += ['Python', 'Git']

reviewer1 = Reviewer('Антон', 'Антонов')
reviewer1.courses_attached += ['Python', 'Java']

reviewer2 = Reviewer('Василий', 'Васильев')
reviewer2.courses_attached += ['Python', 'Git']


reviewer1.rate_hw(student1, 'Python', 8)
reviewer1.rate_hw(student1, 'Python', 9)
reviewer2.rate_hw(student1, 'Git', 10)

reviewer1.rate_hw(student2, 'Python', 10)
reviewer1.rate_hw(student2, 'Python', 10)
reviewer1.rate_hw(student2, 'Java', 10)


student1.rate_lecture(lecturer1, 'Python', 10)
student1.rate_lecture(lecturer1, 'Python', 9)
student1.rate_lecture(lecturer2, 'Git', 10)

student2.rate_lecture(lecturer1, 'Python', 10)
student2.rate_lecture(lecturer2, 'Python', 8)