class StudentNode:
    def __init__(self, roll_number, name, department, cgpa):
        self.roll_number = roll_number
        self.name = name
        self.department = department
        self.cgpa = cgpa
        self.next = None

class StudentLinkedList:
    def __init__(self):
        self.head = None
    
    def add_student(self, roll_number, name, department, cgpa):
        new_student = StudentNode(roll_number, name, department, cgpa)
        
        if self.search_student(roll_number):
            print(f"Error: Student with roll number {roll_number} already exists!")
            return False
        
        if self.head is None:
            self.head = new_student
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_student
        print(f"Student {name} added successfully!")
        return True
    
    def delete_student(self, roll_number):
        if self.head is None:
            print("No students in the record!")
            return False
        
        if self.head.roll_number == roll_number:
            deleted_student = self.head
            self.head = self.head.next
            print(f"Student {deleted_student.name} deleted successfully!")
            return True
        
        current = self.head
        while current.next:
            if current.next.roll_number == roll_number:
                deleted_student = current.next
                current.next = current.next.next
                print(f"Student {deleted_student.name} deleted successfully!")
                return True
            current = current.next
        
        print(f"Student with roll number {roll_number} not found!")
        return False
    
    def search_student(self, roll_number):
        current = self.head
        while current:
            if current.roll_number == roll_number:
                return current
            current = current.next
        return None
    
    def display_all(self):
        if self.head is None:
            print("No students in the record!")
            return
        
        print("\n" + "="*80)
        print(f"{'Roll Number':<12} {'Name':<20} {'Department':<15} {'CGPA':<6}")
        print("="*80)
        
        current = self.head
        while current:
            print(f"{current.roll_number:<12} {current.name:<20} {current.department:<15} {current.cgpa:<6.2f}")
            current = current.next
        print("="*80)
    
    def count_students(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count

def main():
    student_list = StudentLinkedList()
    
    while True:
        print("\n" + "="*50)
        print("    STUDENT RECORD MANAGEMENT SYSTEM")
        print("="*50)
        print("1. Add Student")
        print("2. Search Student")
        print("3. Delete Student")
        print("4. Display All Students")
        print("5. Count Students")
        print("6. Exit")
        print("="*50)
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            try:
                roll_number = int(input("Enter Roll Number: "))
                name = input("Enter Name: ")
                department = input("Enter Department: ")
                cgpa = float(input("Enter CGPA: "))
                
                if cgpa < 0 or cgpa > 10:
                    print("CGPA must be between 0 and 10!")
                    continue
                
                student_list.add_student(roll_number, name, department, cgpa)
                
            except ValueError:
                print("Invalid input! Please enter valid data.")
        
        elif choice == '2':
            try:
                roll_number = int(input("Enter Roll Number to search: "))
                student = student_list.search_student(roll_number)
                if student:
                    print("\nStudent Found:")
                    print(f"Roll Number: {student.roll_number}")
                    print(f"Name: {student.name}")
                    print(f"Department: {student.department}")
                    print(f"CGPA: {student.cgpa:.2f}")
                else:
                    print("Student not found!")
            except ValueError:
                print("Invalid roll number!")
        
        elif choice == '3':
            try:
                roll_number = int(input("Enter Roll Number to delete: "))
                student_list.delete_student(roll_number)
            except ValueError:
                print("Invalid roll number!")
        
        elif choice == '4':
            student_list.display_all()
        
        elif choice == '5':
            count = student_list.count_students()
            print(f"Total number of students: {count}")
        
        elif choice == '6':
            print("Thank you for using the Student Record Management System!")
            break
        
        else:
            print("Invalid choice! Please enter a number between 1-6.")

if __name__ == "__main__":
    main()
