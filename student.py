class Student:
    def __init__(self, student_id, student_name):
        self._student_id = student_id
        self._student_name = student_name

    def get_details(self):
        return (self._student_id, self._student_name)


class Marks(Student):
    def __init__(self, student_id, student_name, marks):
        Student.__init__(self, student_id, student_name)

        self.marks = marks

    def calculate_total(self):
        total = 0
        for mark in self.marks.values():
            total += mark
        return total

    def calculate_average(self):
        total = self.calculate_total()
        count = len(self.marks)
        return total / count
