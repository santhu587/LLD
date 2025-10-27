from Student import Student

def main():
    student1 = Student("Santhu", 22, 101, "Computer Science")
    student2 = student1.clone()

    print("Original Student:", student1)
    print("Cloned Student:", student2)

    # Modify cloned student's name
    student2.name = "Chandra"

    print("\nAfter modifying clone:")
    print("Original Student:", student1)
    print("Cloned Student:", student2)

if __name__ == "__main__":
    main()
