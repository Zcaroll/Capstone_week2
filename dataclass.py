from dataclasses import dataclass

@dataclass
class Student:
    # Stdent information
    name: str
    college_id: int
    gpa: float

def main():
    # Students 
    alice = Student("Alice", 12345, 3.8)
    bob = Student("Bob", 98765, 3.2)

    print(alice)
    print(bob)

main() # Call the main function