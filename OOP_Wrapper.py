print(f"Python OOP Project: Employee Management System".center(52, "-"))
person_record = []
employee_record = []
manager_record = []
developer_record = []
class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def disp_detail(self):
        return f"Person created with name: {self.name} and age: {self.age}"

class employee(person):
    def __init__(self, name, age, emp_id, salary):
        super().__init__(name, age)
        self.emp_id = emp_id
        self.salary = salary

    @property
    def emp_id(self):
        return self._emp_id
    
    @emp_id.setter
    def emp_id(self, value):
        if not str(value).isalnum():
            print("Error! Employee ID must be alphanumeric.....")
        else:
            self._emp_id = value
    
    @property
    def salary(self):
        return self._salary
    
    @salary.setter
    def salary(self, value):
        if value < 0:
            print("Error! Salary cannot be negative.....")
        else:
            self._salary = value
    
    def disp_detail(self):
        return f"Employee created with name: {self.name}, age: {self.age}, emp_id: {self.emp_id} and salary: {self.salary}"

class manager(employee):
    def __init__(self, name, age, emp_id, salary, department):
        super().__init__(name, age, emp_id, salary)
        self.department = department
    def disp_detail(self):
        return f"Manager created with name: {self.name}, age: {self.age}, emp_id: {self.emp_id}, salary: {self.salary} and department: {self.department}"

class developer(employee):
    def __init__(self, name, age, emp_id, salary, programming_language):
        super().__init__(name, age, emp_id, salary)
        self.programming_language = programming_language

while True:
    print('''\nChoose an operation:
1. Create a Person.
2. Create an Employee.
3. Create a Manager.
4. Show Details
5. Exit\n''')

    choice = int(input("Enter your choice: "))
    print()
    match choice:
        case 1:
           name = input("Enter Name: ")
           age = int(input("Enter Age: "))
           p = person(name, age)
           person_record.append(p)
           print(f"\n{p.disp_detail()}\n")
           print(f"Choose another operation".center(31, "-"))
           print()
        case 2:
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            emp_id = input("Enter Employee ID: ")
            salary = float(input("Enter Salary: "))
            e = employee(name, age, emp_id, salary)
            employee_record.append(e)
            print(f"\n{e.disp_detail()}\n")
            print(f"Choose another operation".center(31, "-"))
            print()
        case 3:
            name = input("Enter Name: ")
            age = int(input("Enter Age: "))
            emp_id = input("Enter Employee ID: ")
            salary = float(input("Enter Salary: "))
            department = input("Enter Department: ")
            m = manager(name, age, emp_id, salary, department)
            manager_record.append(m)
            print(f"\n{m.disp_detail()}\n")
            print(f"Choose another operation".center(31, "-"))
            print()
        case 4:
            print('''\nChoose details to show:
1. Person
2. Employee
3. Manager\n''')
            choice = int(input("Enter your choice: "))
            match choice:
                case 1:
                    print("Person Details: \n")
                    if len(person_record)==0:
                        print("No Person found. Please add  to see details....")
                    for p in person_record:
                        print(f"Name: {p.name}")
                        print(f"Age: {p.age}")
                        print()
                case 2:
                    print("Employee Details: \n")
                    if len(employee_record)==0:
                        print("No Employees found. Please add Employee to see details....")
                    for e in employee_record:
                        print(f"Name: {e.name}")
                        print(f"Age: {e.age}")
                        print(f"Employee ID: {e.emp_id}")
                        print(f"Salary: {e.salary}")
                        print()
                case 3:
                    print("Manager Details: \n")
                    if len(manager_record)==0:
                        print("No Manager found. Please add Manager to see details....")
                    for m in manager_record:
                        print(f"Name: {m.name}")
                        print(f"Age: {m.age}")
                        print(f"Employee ID: {m.emp_id}")
                        print(f"Salary: {m.salary}")
                        print(f"Department: {m.department}")
                        print()
        case 5:
            print("Exiting the system. All resources have been freed.")
            print("\nGoodbye!")
            break
        case _:
            print("Invalid choice....")
            