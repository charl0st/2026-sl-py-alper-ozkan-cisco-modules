class InvalidEntering(Exception):
    pass

class School:
    def __init__(self,sch_name,capacity):
        self.sch_name = sch_name
        self.capacity = capacity

    def __str__(self):
        return str(self.sch_name)+' has '+str(self.capacity)


class Student(School):
    def __init__(self,name,age,sc_grade,school,cap):
        self.name = name
        super().__init__(school,cap)
        if (age > 17 or age < 100) and sc_grade >= 0:
            self.age = age
            self.sc_grade = sc_grade
        else:
            raise InvalidEntering('Invail Entering!!!!')

    def __str__(self):
        return self.name + ' has ' + str(self.age) + ' years old' + 'and class level is' + str(self.sc_grade)

class Teacher(School):
    def __init__(self, name, age, branch, school, cap):
        self.name = name
        self.branch = branch
        super().__init__(school, cap)
        if age < 0 or age > 100:
            self.age = age
        else:
            raise InvalidEntering('Invail Entering!!!!')

    def __str__(self):
        return self.name + ' has ' + str(self.age) + ' years old' + 'and branch is' + str(self.branch)



def checkIsSubclass(obj , main_obj):
        return issubclass(obj , main_obj)

def checkIsInstance(obj , main_obj):
        return isinstance(obj , main_obj)


st1 = Student('Alp', 22 ,2,'KUT',200)
st2 = Student('Erdem', 21 ,3,'KUT',200)


tech1 = Teacher('Lukas',30 ,'SL','KUT',200)
tech2 = Teacher('Marin',35 ,'Math','KUT',200)

print(st1)
print(st2)

print(checkIsInstance(st1,Teacher)
print(checkIsInstance(st2,Teacher)
print(checkIsInstance(tech1,Teacher))

print(str(st1 is st2))
print(str(tech1 is tech2))

try :
    error_detch_student = ('Test', -5, -2, 'KUT', 200)
except InvalidEntering as e:
    print(e)

