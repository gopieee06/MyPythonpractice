class Orders:
    def __init__(self,item,price):
        self.item = item
        self.price = price
    def __lt__(self,other):
        return self.price < other.price
    
order1 = Orders("Laptop",50000)
order2 = Orders("Mobile",30000)
if order1 < order2:
    print("Order1 is less expensive than Order2")
else:
    print("Order2 is less expensive than Order1")