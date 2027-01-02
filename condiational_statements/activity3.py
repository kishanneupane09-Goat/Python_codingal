actual_cost = float(input("please enter the actual cost of the item: "))
sale_amount= float(input("please enter the sale amount of the item:"))
if sale_amount>actual_cost:
    amount= sale_amount-actual_cost
    print("the profit is:", amount)
else:
    print("there is loss")