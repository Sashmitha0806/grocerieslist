#item name -> (price, available quantity)
def item_():
    item = input("Item name: ").strip().title()
    if item in store:
        quantity = int(input(f"Enter quantity for {item}: "))
        price, available_qty = store[item]
        quan_(item,quantity,available_qty)
        done_()

    else:
        print("Oops!! The selected item is not available in our store.")
        done_()

def done_():
      done=input("Do you want anything else(type yes or no):")
      if done.lower()=='yes':
        item_()        
      elif done.lower()=='no':
        bill_()
      else:
         print("Please type yes /no ")
         done_()

def quan_(item,quantity,available_qty):
    if quantity <= available_qty:
        cart[item] = cart.get(item, 0) + quantity
    else:
        print(f"Sorry!!!, only {available_qty} {item} available.")

def bill_():
 print("\nYour Bill:")
 total = 0
 print("{:<10} {:<10} {:<10}".format("Item", "Qty", "Subtotal"))
 for item, qty in cart.items():
    price = store[item][0]
    subtotal = price * qty
    total += subtotal
    print("{:<10} {:<10} {:<10}".format(item, qty, subtotal))
 print(f"\nTotal Amount: ₹{total}")
 print ("\t ---------Thank You For Coming !!!! Visit us Again !!!--------")
 
   

print ("\t\t\t\t--------- WELCOME TO OUR STORE---------")
store = {
    "Apples": (30, 50 ),
    "Bananas": (10, 100),
    "Rice": (40, 1000 ),
    "Milk": (25, 30 ),
    "Bread": (20, 25),
    "Curd":(20, 67),
     "Tomato": (20,50)
}
print("\n\n\t\t----Items available in store ------")
print("\n{:<15} {:<15} {:<15}".format("Item", "Price(in ₹)", "Quantity(in kgs/pckts/ltrs)"))
for item, (price, quantity) in store.items():
   print("{:<15} {:<15} {:<15}".format(item, price, quantity))


cart = {}
print ("\n ----NOTE : Enter the quantities in digits alone (no need of mentioning the units)and if you done type 'done' ----")
print("\nEnter the items you want to buy :")
item_()               


