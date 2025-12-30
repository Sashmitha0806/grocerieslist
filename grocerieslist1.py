cus_input = input("Enter the items you want to buy : ")
cus_items = [item.strip().lower() for item in cus_input.split(',')]
qty_input = input("Enter quantity of (cus_input[1]): ")
qty_items = [int(quan_.strip()) for quan_ in qty_input.split(',')]
quantity_in = {"milk":20,
                "tomato":20,
                "mango":20,
                "dal": 20,
                "curd":20
               }
price_list = {
               "milk": 24,
               "tomato": 20,
               "mango": 80,
               "dal": 50,
               "curd": 20
               }

our_items = list(price_list.keys())
billing_details = []
total_cost = 0
for item ,quan_ in zip(cus_items,qty_items):
 if item in our_items :
    stock_= quantity_in.get(item,0)
    if quan_<= stock_:
         price_=price_list[item]
         item_total= price_*quan_
         total_cost+=item_total
         billing_details.append(f"{item} - {quan_} x Rs.{price_} = {item_total}")
    else:
         print(f"{item} - Requested item {item} is out of stock. Only {stock_} available.")

 else:
       print(f"{item} is not available in our store .")
print("\n\t\t----Purchase Summary---")
for detail in billing_details:
    print (detail)

print(f"Total amount to pay : Rs.{total_cost}")
