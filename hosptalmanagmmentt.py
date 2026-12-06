#------------hospital or clinic  management  system-------------
#registeration function

def register_patient():
    patient_id = input("dear coustomur please enter  patient ID: ")
# exception handling
    try:
        with open("patients.txt", "r") as file:
            for line in file:
                if line.split(",")[0] == patient_id:
                    print(" this Patient already exists")
                    return
    except FileNotFoundError:  
      pass

    name = input("please enter full name: ")
    age = input("please enter age: ")
    gender = input("please enter gender: ")
    phone = input("please enter phone number: ")
    complaint = input("please enter medical complaint: ")
# file handeling  on chapter 3
    with open("patients.txt", "a") as file:
        file.write(
            f"{patient_id},{name},{age},{gender},{phone},{complaint}\n"
        )

    print("this patient is registered successfully")

# patients  display information  of patient function
def display_patients():
    try:
        with open("patients.txt", "r") as file:
            print(file.read())

    except FileNotFoundError:
        print("thsi file does not exist")

# search patient  by its id function
def search_patient():
    patient_id = input("please enter  patient ID: ")
    found = False

    try:
        with open("patients.txt", "r") as file:
            for line in file:
                record = line.strip().split(",")

                if record[0] == patient_id:
                    print("Patient found")
                    print("Patient information:", record)
                    found = True
                    break

        if not found:
            print("this patient info is  not found")

    except FileNotFoundError:
        print("File does not exist")


    
# main function 
def main():

    

    print("\n1. Register patient")
    print("2. Display patients")
    print("3. Search patient")
    print("4. Exit")
    while True:

        choice = input("Enter your choice: ")
        
        if choice == "1":
            register_patient()

        elif choice == "2":
            display_patients()

        elif choice == "3":
            search_patient()

        elif choice == "4":
            print("thank you")
            exit()
             

        else:
            print("incorrect choice")
            
for i in range(1,7):  
    password= int(input("please enter your password")) 
    if password==12345:
        print (main()) 
         
         
    else :  
        print("the password is not match you have left ",6-i)