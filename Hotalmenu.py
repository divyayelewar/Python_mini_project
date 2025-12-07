menu={
    'Pizza':100,
    'Pasta':80,
    'Burger':70,
    'Salad':50,
    'Coffee':60
}

print("welcome to Python Restaurant")
print("Pizza: Rs100\nPasta: Rs80\nBurger: Rs70\nSalad: Rs50\nCoffee: Rs60")

order_total=0

item1=input("Enter the name of item you want to order=")
if item1 in menu:
    order_total+=menu[item1]
    print(f"Your item {item1} has been added to your order")
else:
    print(f"Ordered item {item1} is not available!")

another_order=input("Do you want to add another item (yes/no)? ").lower()

if another_order == 'yes':
    item2 =input("Enter the name of second item =")
    if item2 in menu:
        order_total+=menu[item2]
        print(f"Your item {item2} has been added to your order")
    else:
        print(f"Ordered item {item2} is not available!")
else:
    print("No other item added.")

print(f"Total amount of items to pay is Rs {order_total}")
