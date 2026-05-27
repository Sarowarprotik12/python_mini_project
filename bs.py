item=[]
price=[]
quantity=[]
sub_total=0
while True:
    
    list_item =str(input("Enter item name: "))
    if list_item.lower() == "s":
        break;
    price_item=float(input("Enter price: "))
    list_quantity=int(input("Enter quantity: "))
   
    item.append(list_item)
    price.append(price_item)
    quantity.append(list_quantity)
    
    sub_total += price_item * list_quantity
    tax=sub_total*0.05
    total=sub_total+tax
    print("--------------------")
    
    for i in range(len(item)):
        print("Item:", item[i])

    print("Subtotal: $", sub_total)
    print("Tax (5%): $", tax)

    print("--------------------")
    print("TOTAL: $", total)