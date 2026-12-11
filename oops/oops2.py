class student:
    def __init__(self,name,subject,cgpa):
        self.subject=subject
        self.cgpa=cgpa
        self.name=name
    def get_cgpa(self):
        return self.cgpa
    def get_name(self):
        return self.name
stu1=student("Rishabh","Python",9.1)
stu2=student("Sagar","HTML",8.9)
print(stu1.get_cgpa())
print(stu1.get_name())
print(stu1.subject)
print(stu2.get_name())
print(stu2.get_cgpa())
print(stu2.subject)
print(f"{stu1.name} has scored {stu1.cgpa} in {stu1.subject}")
print(f"{stu2.name} has scored {stu2.cgpa} in {stu2.subject}")