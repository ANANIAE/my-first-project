'''num=[1,3,4,7,8,9,10,21,20,30]
sum=0
for i in num:
    sum+=i
print(sum)'''
'''
# inter 5 student name and to make a list
names=[]
print("please enter the 5 student name")
for i in range (5):
    name=input("enter the  sttudent name[i]")
    print(name)
    names.append(name)
print(names)'''
'''
# enter rhe 10 number and separate odd even number
nums=[]
odd=[]
even=[]
for i in range(10):
    num=int(input("enter the number"))
    nums.append(num)
for i in nums:
    if i %2==0:
        even.append(i)
    else:
        odd.append(i)
print("all numbers", nums)
print("the even numbers",even)
print("the odd numbers",odd)'''
nums=()
posetive=()
negative=()
for i in range(5):
    num=int(input("enter the number"))
    nums=nums+ (num,)
print(nums)
for i in nums:
    if i>0:
        posetive=posetive + (i,)
    elif i<0:
        negative=negative +( i, )
print("the number of posetive nnumber is",len(posetive))

