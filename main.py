class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Hello, I am {self.name}."

class Student(Person):
    def study(self):
        return f"{self.name} is currently studying."

student = Student("Angelica")
print("1. Single Inheritance:")
print(student.greet())
print(student.study())
print("-" * 30)

class Job:
    def __init__(self, title):
        self.title = title

class Department:
    def __init__(self, dept):
        self.dept = dept

class Employee(Person, Job, Department):
    def __init__(self, name, title, dept):
        Person.__init__(self, name)
        Job.__init__(self, title)
        Department.__init__(self, dept)
    
    def details(self):
        return f"{self.name} is a {self.title} in the {self.dept} department."

employee = Employee("Anthony", "Web Developer", "IT")
print("2. Multiple Inheritance:")
print(employee.details())
print("-" * 30)

class Vehicle:
    def start_engine(self):
        return "Engine started."

class Car(Vehicle):
    def drive(self):
        return "Car is driving."

class SportsCar(Car):
    def boost(self):
        output = []
        output.append(self.start_engine())
        output.append(self.drive())
        output.append("Boosting speed!")
        return "\n".join(output)

sportscar = SportsCar()
print("3. Multilevel Inheritance:")
print(sportscar.boost())
print("-" * 30)

class Shape:
    def __init__(self, sides):
        self.sides = sides
    
    def info(self):
        return f"This shape has {self.sides} sides."

class Square(Shape):
    def __init__(self, size):
        super().__init__(4)
        self.size = size
    
    def area(self):
        return f"Square area: {self.size * self.size}"

class Triangle(Shape):
    def __init__(self, base, height):
        super().__init__(3)
        self.base = base
        self.height = height
    
    def area(self):
        return f"Triangle area: {0.5 * self.base * self.height}"

square = Square(5)
triangle = Triangle(4, 6)
print("4. Hierarchical Inheritance:")
print(square.info())
print(square.area())
print(triangle.info())
print(triangle.area())
print("-" * 30)

class Project:
    def __init__(self, project_name):
        self.project_name = project_name
    
    def get_project(self):
        return f"Assigned to project: {self.project_name}"

class TeamLead(Employee, Project):
    def __init__(self, name, title, dept, project_name):
        Employee.__init__(self, name, title, dept) 
        Project.__init__(self, project_name)

    def leadership_role(self):
        details_info = self.details()
        project_info = self.get_project()
        return f"{details_info}. Leading the team. {project_info}"

team_lead = TeamLead("Glenda", "Team Lead", "Bussiness Analytics", "Alpha Project")
print("5. Hybrid Inheritance:")
print(team_lead.leadership_role())
print("-" * 30)