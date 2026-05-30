# Global storage
customers = {}
bookings = {}
room_rents = {}
restaurant_bills = {}
gaming_bills = {}
fashion_bills = {}

# Function to add customer
def add_customer():
    cid = input("Enter Customer ID: ")
    name = input("Enter Name: ")
    address = input("Enter Address: ")
    age = input("Enter Age: ")
    country = input("Enter Country: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")
    customers[cid] = {
        "name": name,
        "address": address,
        "age": age,
        "country": country,
        "phone": phone,
        "email": email
    }
    print("✅ Customer added successfully!")

# Function to record booking
def booking_record():
    cid = input("Enter Customer ID: ")
    if cid in customers:
        checkin = input("Enter Check-in Date (YYYY-MM-DD): ")
        checkout = input("Enter Check-out Date (YYYY-MM-DD): ")
        bookings[cid] = {"checkin": checkin, "checkout": checkout}
        print("✅ Booking recorded successfully!")
    else:
        print("❌ Customer not found.")

# Function to calculate room rent
def calculate_room_rent():
    cid = input("Enter Customer ID: ")
    if cid in customers:
        print("Room Types:\n1. Ultra Royal - ₹10000\n2. Royal - ₹5000\n3. Elite - ₹3500\n4. Budget - ₹2500")
        choice = int(input("Choose room type (1-4): "))
        days = int(input("Enter number of days: "))
        rates = {1: 10000, 2: 5000, 3: 3500, 4: 2500}
        rent = rates.get(choice, 0) * days
        room_rents[cid] = rent
        print(f"✅ Room rent for {days} days: ₹{rent}")
    else:
        print("❌ Customer not found.")

# Function to calculate restaurant bill
def restaurant_bill():
    cid = input("Enter Customer ID: ")
    if cid in customers:
        print("Menu:\n1. Veg Combo - ₹300\n2. Non-Veg Combo - ₹500\n3. Mixed Combo - ₹750")
        choice = int(input("Choose dish (1-3): "))
        qty = int(input("Enter quantity: "))
        prices = {1: 300, 2: 500, 3: 750}
        bill = prices.get(choice, 0) * qty
        restaurant_bills[cid] = bill
        print(f"✅ Restaurant bill: ₹{bill}")
    else:
        print("❌ Customer not found.")

# Function to calculate gaming bill
def gaming_bill():
    cid = input("Enter Customer ID: ")
    if cid in customers:
        print("Games:\n1. Table Tennis - ₹150/hr\n2. Bowling - ₹100/hr\n3. VR Gaming - ₹400/hr")
        choice = int(input("Choose game (1-3): "))
        hours = int(input("Enter hours played: "))
        rates = {1: 150, 2: 100, 3: 400}
        bill = rates.get(choice, 0) * hours
        gaming_bills[cid] = bill
        print(f"✅ Gaming bill: ₹{bill}")
    else:
        print("❌ Customer not found.")

# Function to calculate fashion bill
def fashion_bill():
    cid = input("Enter Customer ID: ")
    if cid in customers:
        print("Fashion Items:\n1. Shirt - ₹1500\n2. Jeans - ₹4000\n3. Gown - ₹3000")
        choice = int(input("Choose item (1-3): "))
        qty = int(input("Enter quantity: "))
        prices = {1: 1500, 2: 4000, 3: 3000}
        bill = prices.get(choice, 0) * qty
        fashion_bills[cid] = bill
        print(f"✅ Fashion bill: ₹{bill}")
    else:
        print("❌ Customer not found.")

# Function to generate total bill
def generate_total_bill():
    cid = input("Enter Customer ID: ")
    if cid in customers:
        total = (
            room_rents.get(cid, 0) +
            restaurant_bills.get(cid, 0) +
            gaming_bills.get(cid, 0) +
            fashion_bills.get(cid, 0)
        )
        print("\n🧾 Final Bill Summary")
        print(f"Customer Name: {customers[cid]['name']}")
        print(f"Room Rent: ₹{room_rents.get(cid, 0)}")
        print(f"Restaurant Bill: ₹{restaurant_bills.get(cid, 0)}")
        print(f"Gaming Bill: ₹{gaming_bills.get(cid, 0)}")
        print(f"Fashion Bill: ₹{fashion_bills.get(cid, 0)}")
        print(f"Total Amount: ₹{total}")
    else:
        print("❌ Customer not found.")

# Main menu
def main():
    while True:
        print("\n🏨 Hotel Management Menu")
        print("1. Add Customer")
        print("2. Record Booking")
        print("3. Calculate Room Rent")
        print("4. Restaurant Bill")
        print("5. Gaming Bill")
        print("6. Fashion Bill")
        print("7. Generate Total Bill")
        print("8. Exit")

        choice = input("Enter your choice: ")
        if choice == '1':
            add_customer()
        elif choice == '2':
            booking_record()
        elif choice == '3':
            calculate_room_rent()
        elif choice == '4':
            restaurant_bill()
        elif choice == '5':
            gaming_bill()
        elif choice == '6':
            fashion_bill()
        elif choice == '7':
            generate_total_bill()
        elif choice == '8':
            print("👋 Exiting Hotel Management System. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.")

# Run the program
main()