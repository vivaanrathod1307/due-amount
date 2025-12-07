def calculate_due_amount():
 bill=input("Enter the total bill amount: ")
 amount=input("Enter the amount paid: ")
 due_amount=(float(bill)-float(amount))
 return due_amount
result=calculate_due_amount()
print("The due amount is:", result)
calculate_due_amount()
