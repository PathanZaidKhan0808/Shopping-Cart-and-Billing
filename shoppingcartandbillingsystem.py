products = {
    101: {"name": "Laptop", "price": 45000},
    102: {"name": "Mouse", "price": 500},
    103: {"name": "Keyboard", "price": 1200},
    104: {"name": "Monitor", "price": 8000},
    105: {"name": "Headphones", "price": 1500}
}

cart = {}

def main_menu():
    while True:
        print("\n========== SHOPPING CART SYSTEM ==========")
        print("\n1. Show Product List \n2. Add Product to Cart \n3. View Cart \n4. Remove Product from Cart \n5. Generate Bill \n6. Exit")
        choice = int(input("\nEnter your choice : "))

        if choice == 1:
            # Task 1: Show Product List
            print("\n---------- ALL AVAILABLE PRODUCTS ----------")

            print(f"{'Product ID':<15}{'Product Name':<20}{'Price'}")
            print("-"*44)
            for product_id, product in products.items():
                print(f"{product_id:<15}{product['name']:<20}{product['price']}")

        elif choice == 2:
            # Task 2: Add Product to Cart
            print("\n---------- ADD PRODUCT TO CART ----------")
            product_id = int(input("Enter Product ID : "))

            if product_id in products:
                quantity = int(input("Enter Quantity : "))

                if quantity > 0:
                    if product_id in cart:
                        cart[product_id]["quantity"] += quantity
                        print("Cart quantity increased!")
                    else:
                        cart[product_id] = {
                            "name": products[product_id]["name"],
                            "price": products[product_id]["price"],
                            "quantity": quantity
                        }
                        print("Product added to cart!")
                else:
                    print("Please enter a valid quantity!")

            else:
                print("Invalid Product ID!")

        elif choice == 3:
            # Task 3: View Cart
            print("\n---------- ALL PRODUCTS IN CART ----------")

            if not cart:
                print("Your cart is empty!")

            else:
                print(f"{'Product ID':<15}{'Product Name':<18}{'Price':<11}{'Quantity':<13}{'Subtotal'}")
                print("-"*68)

                for product_id, product in cart.items():
                    subtotal = product['price'] * product['quantity']
                    print(f"{product_id:<15}{product['name']:<18}{product['price']:<11}{product['quantity']:<13}{subtotal}")
        elif choice == 4:
            # Task 4: Remove Product from Cart
            print("\n---------- REMOVE PRODUCTS FROM CART ----------")

            if not cart:
                print("Your cart is empty!")
            else:            
                product_id = int(input("Enter Product ID : "))

                if product_id in cart:
                    cart.pop(product_id)
                    print("Product removed from cart successfully!")
                else:
                    print("Product not found in cart!")

        elif choice == 5:
            # Task 5: Generate Bill
            print("\n---------- GENERATE BILL ----------")

            if not cart:
                print("Add products first!")

            else:            
                print(f"{'Product Name':<18}{'Price':<11}{'Quantity':<13}{'Subtotal'}")
                print("-"*68)
                total_amount = 0
                for id, product in cart.items():
                    subtotal = product['price'] * product['quantity']
                    print(f"{product['name']:<18}{product['price']:<11}{product['quantity']:<13}{subtotal}")
                    total_amount += subtotal
                print("-"*60)
                print(f"\nTotal Amount : {total_amount}")

                if total_amount > 10000:
                    discount = total_amount * 10 / 100
                    final_pay_amount = total_amount - discount
                    print(f"Discount (10%) : {discount}")
                else:
                    final_pay_amount = total_amount
                    print(f"Discount : 0")
                print(f"Final Payable Amount : ₹{final_pay_amount:.2f}")

        elif choice == 6:
            print("\n----- Thank You For Visiting! -----")
            break

        else:
            print("\nInvalid Option")

main_menu()