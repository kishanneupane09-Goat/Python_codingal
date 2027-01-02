cp=100
sp=120
if cp<sp:
    print("there is profit")
    profit=sp-cp
    print("the profit is",profit)
else:
    print("there is loss")
    loss=cp-sp
    print("the loss is",loss)
