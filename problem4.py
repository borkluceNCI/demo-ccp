print("Hello Bob, how are you? ")
payRate = input("Enter your pay rate: ")
regularHours = input("Enter how many hours you will work regularly: ")
overtimeHours = input("Enter how many hours you will work overtime: ")  

basicPay = float(payRate)*float(regularHours)
overtimePay = float(payRate)*1.5*float(overtimeHours)
totalPay = basicPay + overtimePay

print("Your basic pay is: " + str(basicPay) + " euros")
print("Your overtime pay is: " + str(overtimePay) + " euros")
print("Your total pay is: " + str(totalPay) + " euros")
