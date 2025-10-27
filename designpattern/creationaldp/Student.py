from protypepattern import Prototype
import copy
class Student(Prototype):
    def __init__(self,name ,age,rollno,subjects):
        self.name=name
        self.age=age
        self.rollno=rollno
        self.subjects=subjects
    def clone(self):
        return copy.deepcopy(self)
    def __str__(self):
        return f"Student(name:{self.name},{self.age},{self.rollno},{self.subjects})"
    