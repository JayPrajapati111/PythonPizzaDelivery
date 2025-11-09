print("                                     Welcome to Python Pizza Deliveries!                         ")
size = input("What size Pizza do you want? S, M or L: ").upper()
paneer= input("Do you want Paneer on your pizza?-(Y or N): ").upper()
chicken = input("Do you want Chicken on your pizza?-(Y or N): ").upper()
extra_cheese = input("Do you want extra cheese?-(Y or N): ").upper()

bill = 0
if size == "S":
    bill += 99
elif size == "M":
    bill += 149
else:
    bill += 199

if paneer== "Y":
    if size == "S":
        bill  += 20
    else:
        bill  += 30

if chicken == "Y":
    if size == "S":
        bill  += 30
    else:
        bill  += 50

if extra_cheese == "Y":
    bill += 25
gst_amount = (bill * 5/100)
total_bill = bill + gst_amount
print(f"Your final Bill is: ₹{round(total_bill)}")
print("Thanks For Visiting Python Pizza Deliveries,Come Visit Soon again.!")
