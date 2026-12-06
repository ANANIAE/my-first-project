'''file=open("student.txt","w")
name=["Anania","Abebe","hirut"]
for i in name:
    file.write(i+"\n")
file.close()'''
#ANOTHER METHOD TO WRITING FILE 
file=open("student.txt","w")
name=["Anania\n","Abebe\n","hirut\n"]
file.writelines(name)
file.close()

#READING TO A FILE
file=open("student.txt","r")
print(file.readline())
file.close()

#APPENDING TO THE FILE
file=open("student.txt","a")
file.write("\n these are a softwware department second year student")
file.close()

# WITHOUT CLOSE WE CAN USE WITH OPEN()
with open("student.txt","r") as file:
    print(file.read())