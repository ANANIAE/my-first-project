
# Initialize balance
balance = 1000

# --- Deposit Section ---
deposit = float(input("Enter deposit amount: "))

if deposit >= 0:
    balance += deposit
    print(f"Deposit successful. New balance: {balance}")
else:
    print("Invalid deposit. Deposit cannot be negative.")

# --- Withdrawal Section ---
withdraw = float(input("Enter withdrawal amount: "))

if withdraw < 0:
    print("Invalid withdrawal. Amount cannot be negative.")
elif withdraw > balance:
    print("Withdrawal rejected. Insufficient balance.")
    print(f"Available balance: {balance}")
else:
    balance -= withdraw
    print(f"Withdrawal successful. New balance: {balance}")