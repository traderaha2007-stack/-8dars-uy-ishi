from abc import ABC, abstractmethod


class Exam(ABC):
    def __init__(self, student_name, exam_date):
        self._student_name = student_name
        self._exam_date = exam_date
        self._score = 0

    def set_score(self, score):
        if 0 <= score <= 100:
            self._score = score
        else:
            raise ValueError("Ball 0–100 oralig‘ida bo‘lishi shart!!!")

    def get_score(self):
        return self._score

    def get_student_name(self):
        return self._student_name

    def get_exam_date(self):
        return self._exam_date

    @abstractmethod
    def calculate_grade(self):
        pass

class MathExam(Exam):
    def __init__(self, student_name, exam_date, correct_answers, total_questions):
        super().__init__(student_name, exam_date)
        self.correct_answers = correct_answers
        self.total_questions = total_questions


    def _calculate_score(self):
        percent = (self.correct_answers / self.total_questions) * 100
        self.set_score(percent)

    def calculate_grade(self):
        score = self.get_score()
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        else:
            return "F"

class PhysicsExam(Exam):
    def __init__(self, student_name, exam_date, lab_score, theory_score):
        super().__init__(student_name, exam_date)
        self.lab_score = lab_score
        self.theory_score = theory_score


    def _calculate_score(self):
        total = self.lab_score + self.theory_score
        self.set_score(total)

    def calculate_grade(self):
        score = self.get_score()
        if score >= 86:
            return 5
        elif score >= 71:
            return 4
        elif score >= 56:
            return 3
        else:
            return 2

class EnglishExam(Exam):
    def __init__(self, student_name, exam_date, reading, writing, speaking, listening):
        super().__init__(student_name, exam_date)
        self.reading = reading
        self.writing = writing
        self.speaking = speaking
        self.listening = listening
        self._calculate_score()

    def _calculate_score(self):
        average = (self.reading + self.writing + self.speaking + self.listening) / 4
        self.set_score(average)

    def calculate_grade(self):
        score = self.get_score()
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        else:
            return "F"


math = MathExam("Toxir", 2.12, 15, 25)
print(math.get_student_name(), math.get_score(), math.calculate_grade())

physics = PhysicsExam("Sobir", 3.5, 45, 47)
print(physics.get_score(), physics.calculate_grade())

english = EnglishExam("Bakir", 1.30, 80, 85, 90, 95)
print(english.get_score(), english.calculate_grade())
