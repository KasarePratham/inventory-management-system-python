from datetime import datetime, date

inventory = []
bills = []

def find_product_by_barcode(barcode):
    for product in inventory:
        if product['Barcode'] == barcode:
            return product
    return None

while True:
    print("="*50)
    print("MODULES".center(50))
    print("="*50)
    print("1. Add Product in Inventory")
    print("2. Stock")
    print("3. Make Bill")
    print("4. Billing History")
    print("5. Daily Sales")
    print("6. Exit")
    print("="*50)
    choice = int(input("Enter Module Number :"))
    print("="*50)
    if choice == 1:
        print("="*50)
        print("Add Inventory".center(50))
        print("="*50)
        code = input("Enter Barcode :")
        duplicate = False
        for i in inventory:
            if i['Barcode'] == code:
                print(f"Duplicate Barcode {code} assined for {i['Name']} :")
                check = input("Do you want to add Quantity? (y/n) :")
                if check.lower() == "y":
                    quantity2 = int(input("How Much Quantity You Want to add :"))
                    i['Quantity'] = i['Quantity'] + quantity2
                    print("Quantity Added Sucessfully")
                else:
                    print("Product Not Added")
                duplicate = True
                break
        if duplicate:
            continue
        name = input("Enter Product Name :")
        category = input("Enter Product Category :")
        wholesale = float(input("Enter Wholesale Rate :"))
        price = float(input("Enter Sale Rate :"))
        qty = int(input("Enter Quantity :"))
        today_date = date.today()
        product = {
            "Barcode" : code,
            "Name" : name,
            "Category" : category,
            "Wholesale" : wholesale,
            "Price" : price,
            "Quantity" : qty,
            "Date": today_date
        }
        inventory.append(product)
        print("Product Added Successfully")
    elif choice == 2:
        if len(inventory) == 0:
            print("No Products Added yet")
        else:
            i = 1
            for e in inventory:
                print(f"{i}. {e['Barcode']} | {e['Name']} | {e['Category']} | {e['Wholesale']} | {e['Price']} | {e['Quantity']} | {e['Date']} ")
                i = i+1

    elif choice == 3:
        print("="*50)
        print("Sales Entry".center(50))
        print("="*50)
        cart = []
        total = 0
        while True:
            barcode = input("Enter Barcode (or '=' to finish): ")
            if barcode == "=":
                if len(cart) == 0:
                    print("No Items Added Yet")
                else:
                    print("\n" + "="*50)
                    print("CART SUMMARY".center(50))
                    print("="*50)
                    n = 1
                    for i in cart:
                        print(f"{n}. {i['Barcode']} | {i['Name']} | ₹{i['Price']} | {i['Quantity']} | ₹{i['Subtotal']}")
                        n = n+1
                    print("="*50)
                    print(f"TOTAL AMOUNT: ₹{total}")
                    print("="*50)
                    save = input("Confirm Bill (y/n) :")
                    if save.lower() == "y":
                        bill_record = {
                            'bill_no' : len(bills)+1,
                            'timestamp' : date.today(),
                            'items' : cart.copy(),
                            'total' : total
                        }
                        bills.append(bill_record)
                        cart.clear()
                        print(f"Bill #{bill_record['bill_no']} Saved Successfully")
                    elif save.lower() == "n":
                        for item in cart:
                            original_product = find_product_by_barcode(item['Barcode'])
                            if original_product:
                                original_product['Quantity'] += item['Quantity']
                        cart.clear()
                        print("Bill Cancelled. Stock Restored.")
                break 
            else:
                product = find_product_by_barcode(barcode)
                if product is None:
                    print("Product not found!")
                    continue
            
                bill_qty = int(input("Enter Quantity: "))
                if bill_qty > product['Quantity']:
                    print(f"Only {product['Quantity']} in stock!")
                    continue
            
                line = {
                    'Barcode': product['Barcode'],
                    'Name': product['Name'],
                    'Price': product['Price'],
                    'Quantity': bill_qty,
                    'Subtotal': product['Price'] * bill_qty
                }
                cart.append(line)
                total += line['Subtotal']
                product['Quantity'] -= bill_qty
                print(f"Added {bill_qty} x {product['Name']} | total: ₹{total}")
    elif choice == 4:
        if len(bills) == 0:
            print("No bills found...!")
        else:
            print("="*50)
            print("BILLING HISTORY".center(50))
            print("="*50)
            for bill in bills:
                total_items = 0
                for item in bill['items']: 
                    total_items += item['Quantity']
                print(f"Bill #{bill['bill_no']} | Date: {bill['timestamp']} | Total: ₹{bill['total']} | {total_items}")
                print("-"*50)
    elif choice == 5:
        if len(bills) == 0:
            print("No sale far...")
        else:
            today = date.today()
            today_sale = 0
            today_bills = 0
            today_items = 0

            for bill in bills:
                if bill['timestamp'] == today:
                    today_sale = today_sale + bill['total']
                    today_bills = today_bills + 1
                    for item in bill['items']:
                        today_items = today_items + item['Quantity']
            print("*"*50)    
            print("Daily Sales Report".center(50))
            print("*"*50)
            print("Date :",today)
            print("Total Sale :",today_sale)
            print("Total Bills :",today_bills)
            print("Total Item Sold :",today_items)
            print("*"*50)
    elif choice == 6:
        print("Thank You For Using Inventory Management System....!")
        break
    else:
        print("Invalid choice (Choose between 1 - 6)")
        
