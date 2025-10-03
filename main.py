from classes.auth import Author
from classes.admin import Admin
from classes.cart import Cart
from classes.customer import Customer
from classes.employee import Employee
from classes.inventory import Inventory
from classes.order import Order
from classes.payment import Payment
from classes.product import Product
from classes.reciept import Reciept

def login_menu(auth):
    print("1. Login")
    print("2. Register")
    print("3. Exit")

    input_choice = input("Enter your choice: ")
    if input_choice not in ['1', '2', '3']:
        print("Invalid choice. Please try again.")
        return login_menu(auth)
    
    if input_choice == '1':
        name = input("Enter your name: ")
        password = input("Enter your password: ")
        account = auth.login(name, password)

        if account == None:
            print("Invalid credentials. Please try again.")
            return login_menu(auth)
        
        if account["role"] == "admin":
            return ("admin", account["user"])
        elif account["role"] == "employee":
            return ("employee", account["user"])
        elif account["role"] == "customer":
            return ("customer", account["user"])
        
    elif input_choice == '2':
        name = input("Enter your name: ")
        password = input("Enter your password: ")

        cart = Cart()
        customer = auth.register_customer(name, password, cart)
        print(f"Customer {name} registered successfully. Please login to continue.")
        return login_menu(auth)
        

def admin_menu(admin, inv, employees, auth):
    while True:
        print("\nAdmin Menu:")
        print("1. Add Product")
        print("2. Remove Product")
        print("3. Hire Employee")
        print("4. View Inventory")
        print("5. View Employees")
        print("6. Logout")
        choice = input("Enter your choice: ")
        if choice == '1':
            name = input("Enter product name: ")
            price = float(input("Enter product price: "))
            quantity = int(input("Enter product quantity: "))
            category = input("Enter product category: ")
            product = Product(name, price, quantity, category)
            admin.add_product(inv, product)
            print(f"Product {name} added successfully.")
        elif choice == '2':
            prod_id = input("Enter product ID to remove: ")
            prod = inv.get_product(prod_id.upper())
            if prod:
                admin.remove_product(inv, prod)
                print(f"Product {prod.name} removed successfully.")
            else:
                print("Product not found.")
        elif choice == '3':
            name = input("Enter employee name: ")
            password = input("Enter employee password: ")
            role = input("Enter employee role: ")
            employee = auth.register_employee(name, password, role)
            admin.hire_employees(employees, employee)
            print(f"Employee {name} hired successfully.")
        elif choice == '4':
            inv.list_products()
        elif choice == '5':
            print("Employees:")
            for emp in employees:
                print(emp)
        elif choice == '6':
            print("Logging out...")
            break
        else:
            print("Invalid choice. Please try again.")

def employee_menu(user, inv, auth):
    while True:
        print("\nEmployee Menu:")
        print("1. View Inventory")
        print("2. Logout")
        choice = input("Enter your choice: ")
        if choice == '1':
            inv.list_products()
        elif choice == '2':
            print("Logging out...")
            break
        else:
            print("Invalid choice. Please try again.")

def customer_menu(user, inv, auth):
    while True:
        print("\nCustomer Menu:")
        print("1. View Products")
        print("2. Add to Cart")
        print("3. View Cart")
        print("4. Remove From Cart")
        print("5. Checkout")
        print("6. Logout")
        choice = input("Enter your choice: ")
        if choice == '1':
            inv.list_products()
        elif choice == '2':
            prod_id = input("Enter Product ID to add to cart: ")
            prod = inv.get_product(prod_id.upper())
            if prod:
                quantity = int(input("Enter quantity: "))
                if prod.is_available(quantity):
                    user.add_to_cart(prod, quantity)
                    prod.update_stock(-quantity)
                    print(f"Added {quantity} of {prod.name} to cart.")
                else:
                    print("Not enough stock.")
            else:
                print("Product not found.")
        elif choice == '3':
            print(user.cart)
        elif choice == '4':
            prod_id = input("Enter Product ID to remove from cart: ")
            prod = inv.get_product(prod_id.upper())
            if prod:
                quantity = int(input("Enter quantity to remove: "))
                user.remove_from_cart(prod, quantity)
            else:
                print("Product not found.")
        elif choice == '5':
            if not user.cart.items:
                print("Your cart is empty.")
            else:
                order = Order(user, user.cart.items, "Pending", user.cart.calculate_total())
                payment_method = input("Enter payment method (Cash/Credit Card): ").lower()
                if payment_method not in ['cash', 'credit card']:
                    print("Invalid payment method.")
                    continue
                payment = Payment(payment_method, order.total, "Pending")
                payment.process()
                order.mark_paid()
                receipt = Reciept(order, payment)
                receipt.print_reciept()
                user.cart.clear()
                print("Checkout successful. Thank you for your purchase!")
        elif choice == '6':
            print("Logging out...")
            break
        else:
            print("Invalid choice. Please try again.")

def main():
    inv = Inventory()

    # Authenticator
    auth = Author()

    adm = auth.register_admin("David", "1234")

    cart1 = Cart()
    customer1 = auth.register_customer("Liam", "1234", cart1)

    # Add products
    prod_one = Product("Apple", 5, 20, "Fruit")
    prod_two = Product("Banana", 2, 10, "Fruit")
    prod_three = Product("Milk", 10, 30, "Dairy")
    prod_four = Product("Bread", 7, 25, "Bakery")
    prod_five = Product("Eggs", 12, 40, "Dairy")
    prod_six = Product("Tomato", 3, 50, "Vegetable")
    prod_seven = Product("Chicken Breast", 25, 15, "Meat")
    prod_eight = Product("Orange Juice", 8, 20, "Beverage")
    for prod in [prod_one, prod_two, prod_three, prod_four, prod_five, prod_six, prod_seven, prod_eight]:
        adm.add_product(inv, prod)

    employees = []
    adm.hire_employees(employees, auth.register_employee("Sais", "1234" , "Cashier"))
    adm.hire_employees(employees, auth.register_employee("Khaled", "1234" , "Manager"))

    print("=======================")
    print("Welcome To The Superrrr Market")

    role, user = login_menu(auth)
    if role == "admin":
        admin_menu(user, inv, employees, auth)
    elif role == "employee":
        employee_menu(user, inv, auth)
    elif role == "customer":
        customer_menu(user, inv, auth)
    else:
        print("Invalid role.")

if __name__ == "__main__":
    main()