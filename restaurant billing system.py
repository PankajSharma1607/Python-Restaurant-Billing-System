import datetime
now=datetime.datetime.now()
c_time=now.strftime("%d/%m/%y, %H:%M")
print("------------ Menu -------------")
print("Dosa         -      ₹20")
print("Idly         -      ₹7")
print("Vada         -      ₹10")
print("Chapathi     -      ₹12")
print("Fried Rice   -      ₹40")
print("Biryani      -      ₹120")
print("Tea          -      ₹12")
print("Coffee       -      ₹15")

menu={"dosa":20,
      "idly":7,
      "vada":10,
      "chapathi":12,
      "fried rice":40,
      "biryani":120,
      "tea":12,
      "coffee":15,
      }#dict
money=int(input("Enter cash in hand:"))#money in hand
orders=[]
total=0
bill_no=0


while True:
    
    order=input("Enter item to order(or type 'done' to complete order):").lower()#input item or type done to finish
    
   
    
    if order == "done":
        bill_no+=1
        break
    qty=int(input("Enter Quantity: "))
         
    if order in menu:
        orders.append(order)#to add items in the empty list
        print(f"Item added: {order} - {menu[order]} x {qty}")
    else:
        print("Item Unavailable")

total=sum(menu[item]*qty for item in orders)#to add all ordered items
print("\n-------Billing--------")
print("Bill Number: ",bill_no)
print("\nYour Orders:",orders,"x",qty)#show orders
print("Total Bill: ₹",total)#total bill
print("Bill Time",c_time)
if total <= money:
    print("Payment Successfull")
    print("Thank You")
else:
    print("Not Enough Money")
while True:
    total_cash=money-total
    if total_cash < 0:
        break
    print("Your Cash in Hand: ",total_cash)
    break

            
      
    
