# 2
class Student:
    def __init__(self, name, age, grade, password):
        self.name = name
        self.age = age
        self._grade = grade
        self.__password = password

    def study(self, hours):
        self._grade += hours

    def check_password(self, pw):
        print(f"password: {self.__password}")

    def info(self):
        print(f"name: {self.name}, age: {self.age}, grade: {self._grade}, password: {self.__password}")


s1 = Student("Ali", 16, 70, "IUD20E8")
s1.study(10)
s1.check_password(True)
s1.info()
