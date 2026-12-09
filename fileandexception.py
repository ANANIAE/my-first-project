with open("file.txt","w") as file:
    file.writelines([
        'anania,85\n','abigia,90\n','mahlet,78\n','amanuel,67\n','kirubel,99\n'])
with open("file.txt","r") as file:
    print(file.readlines())
with open("file.txt","a") as file:
    file.write("these are thhe 2nd year software students")
#update the file
with open("file.txt","r") as file:
    record=file.readlines()
with open("file.txt","w") as file:
    for line in record:
        if line.startswith("anania"):
            file.write("anania,89, 'software\n")
        else:
            file.write(line)
print("sucessfull update")
with open("file.txt","r") as file:
    file.readlines()
    # search fiile
search_name=input("enter the name")
try:
    with open("file.txt ","r") as file:
        found=False
        for line in file:
            student_name=line.strip().split(",")[0]
            if student_name.lower()==search_name.lower():
                print("the name is found")
                print("name:",student_name)
                found=True
                break
        if not found:
            print("the student name is not found")
except FileNotFoundError:
    print("the file is not exist")





