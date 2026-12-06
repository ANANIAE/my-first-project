'''print all even number from 2 through
a user entered limit'''
# Accept limit from user
limit = int(input("Enter the upper limit: "))

# Loop from 2 to limit, stepping by 2 (even numbers only)
for num in range(2, limit , 2):
    print(num, end=" ")
print()