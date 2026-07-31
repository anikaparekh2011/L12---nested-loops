apples = 10 
bananas = 15 
carrots = 20 
cucumbers = 25
yogurt = 30

name = input("enter your name: ")
print(f"hi {name} please choose from this list what you want to buy")
print("apples, bananas, carrots, cucumbers, yogurt")
idx = 1
amount = 0
while idx <= 100:
    item = input("Please enter what you want: ")
    if item == "apples":
        amount = amount + 10
    elif item == "bananas":
        amount = amount + 15
    elif item == "carrots":
        amount += 20
    elif item == "cucumbers": 
        amount += 25
    else: 
        print("do want to buy more?")
    decision = str(input("do you want more items, yes/no?: "))

if decision == "yes":
    idx = idx + 1
elif decision == "no":
    idx == 100
else: 
    idx == 100

    print(amount)

 

