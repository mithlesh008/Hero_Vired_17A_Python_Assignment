# This Python program that simulates an ATM withdrawal system. 
# The program should validate the withdrawal request 
# based on multiple conditions before processing it. 
def atm_withdrawal(withdrawal_amount):
    current_balance = 5000
    if withdrawal_amount <= 0:
        print("Error: Withdrawal amount must be greater than 0")
        return False
    if withdrawal_amount % 500 != 0:
        print("Error: Withdrawal amount must be multiple of 500")
        return False
    if withdrawal_amount > 5000:
        print(f"Error: Insufficient balance. Available: {current_balance}")
        return False
    remaining_balance = current_balance - withdrawal_amount
    print(f"Withdrawal successful. Amount: {withdrawal_amount}")
    print(f"Remaining balance: {remaining_balance}")
    return True
withdrawl_amount = int(input("Enter Amount to withdrawl: "))
atm_withdrawal(withdrawl_amount)