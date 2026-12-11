class student:
    collegename="ABC"
    pi=3.1
    def __init__(self,name,cgpa):
        self.cgpa=cgpa
        self.name=name
        self.pi=3.14
stu1=student("Rishabh ",9.1)
stu2=student("Sagar",9.3)
print(f" {stu1.name} from {student.collegename} has scored {stu1.cgpa}")
print(f" {stu2.name} from {student.collegename} has scored {stu2.cgpa}")
print(stu1.pi)
print(student.pi)