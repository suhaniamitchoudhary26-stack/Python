Principle = float(input("Enter principal amount:"))
Rate = float(input("Enter interest rate:"))
Time = float( input("Enter time in years:"))

Interest = (Principle * Rate * Time / 100)
Amount = (Principle + Interest)

print("Simple interest is:",Interest)
print("Total Amount is:",Amount)