bill = float(input("Enter the total bill amount (₹): "))
# Apply discount based on conditions
if bill >= 5000:
    discount = bill * 0.20
elif bill >= 3000:
    discount = bill * 0.10
elif bill >= 1000:
    discount = bill * 0.05
else:
    discount = 0

final_amount = bill - discount
print("\n========== BILL SUMMARY ==========")
print(f"Total Bill     : ₹{bill:.2f}")
print(f"Discount Given : ₹{discount:.2f}")
print(f"Final Amount   : ₹{final_amount:.2f}")
print("==================================")
