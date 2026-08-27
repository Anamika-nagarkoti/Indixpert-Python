import os
import uuid


def login():

    
    while True:
        email = input("Enter email: ")

        if "@" in email and "." in email:
            break
        else:
            print("Please enter a valid email.")

    
    while True:
        password = input("Enter password: ")

        if len(password) >= 4:
            break
        else:
            print("Password must contain at least 4 characters.")

    print("Login successful")


def registration():

    id = str(uuid.uuid4())[:8]

    while True:
        name = input("Enter your name: ")

        if name.replace(" ", "").isalpha():
            break
        else:
            print("Please enter a valid name.")

    
    while True:
        age = input("Enter your age: ")

        if age.isdigit() and 1 <= int(age) <= 100:
            break
        else:
            print("Please enter a valid age.")

    
    while True:
        email = input("Enter your email: ")

        if "@" in email and "." in email:
            break
        else:
            print("Please enter a valid email.")

    
    address = input("Enter your address: ")

    
    while True:
        country = input("Enter your country: ")

        if country.replace(" ", "").isalpha():
            break
        else:
            print("Please enter a valid country.")

    
    with open("students.txt", "a") as file:
        file.write(
            f"{id},{name},{age},{email},{address},{country}\n"
        )

    print("\nRegistration successful")
    print("ID:", id)
    print("Name:", name)
    print("Age:", age)
    print("Email:", email)
    print("Address:", address)
    print("Country:", country)


def student_data():

    try:

        
        if not os.path.exists("logs"):
            os.mkdir("logs")

        
        file = open("students.txt", "r")
        lines = file.readlines()


        f = open("students_output.txt", "w")

        for line in lines:

            line = line.strip()
            fields = line.split(",")

        
            if len(fields) == 6:

                email = fields[3]

                
                if "@" not in email:

                    print(
                        f"{fields[0]} - "
                        f"{fields[1]} - invalid"
                    )
                    print("Reason: @ is missing")

                elif "." not in email:

                    print(
                        f"{fields[0]} - "
                        f"{fields[1]} - invalid"
                    )
                    print("Reason: . is missing")

                else:

                    
                    f.write(
                        f"id:{fields[0]} | "
                        f"name:{fields[1]} | "
                        f"age:{fields[2]}\n"
                    )

                    f.write(
                        f"email:{fields[3]}\n"
                    )

                    f.write(
                        f"location:{fields[4]}, "
                        f"{fields[5]}\n"
                    )

                    print(
                        f"{fields[0]} - "
                        f"{fields[1]} - valid"
                    )

            else:

                print("Invalid record")

    
        file.close()
        f.close()

    except Exception as e:

        print("Error:", e)

        with open("logs/error.log", "a") as error_file:
            error_file.write(str(e) + "\n")



while True:

    print("\n===== MENU =====")
    print("1. Registration")
    print("2. Login")
    print("3. Student Data")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        registration()

    elif choice == "2":

        login()

    elif choice == "3":

        student_data()

    elif choice == "4":

        print("Program closed")
        break

    else:

        print("Invalid choice")

