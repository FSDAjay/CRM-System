import json
import os

DATA_FILE = "customers.json"

class Customer:
    def __init__(self, customer_id, name, email, phone):
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.phone = phone

    def to_dict(self):
        return {
            "id": self.customer_id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone
        }

    @staticmethod
    def from_dict(data):
        return Customer(data["id"], data["name"], data["email"], data["phone"])

class CRMSystem:
    def __init__(self):
        self.customers = {}
        self.load_data()

    def add_customer(self, customer):
        if customer.customer_id in self.customers:
            print("Customer ID already exists.")
            return
        self.customers[customer.customer_id] = customer
        print("Customer added successfully.")

    def view_customers(self):
        if not self.customers:
            print("No customers found.")
            return
        for customer in self.customers.values():
            print(f"ID: {customer.customer_id}, Name: {customer.name}, Email: {customer.email}, Phone: {customer.phone}")

    def search_customer(self, customer_id):
        customer = self.customers.get(customer_id)
        if customer:
            print(f"Found - ID: {customer.customer_id}, Name: {customer.name}, Email: {customer.email}, Phone: {customer.phone}")
        else:
            print("Customer not found.")

    def update_customer(self, customer_id, name=None, email=None, phone=None):
        customer = self.customers.get(customer_id)
        if customer:
            if name:
                customer.name = name
            if email:
                customer.email = email
            if phone:
                customer.phone = phone
            print("Customer updated successfully.")
        else:
            print("Customer not found.")

    def delete_customer(self, customer_id):
        if customer_id in self.customers:
            del self.customers[customer_id]
            print("Customer deleted.")
        else:
            print("Customer not found.")

    def save_data(self):
        with open(DATA_FILE, "w") as f:
            json.dump({cid: cust.to_dict() for cid, cust in self.customers.items()}, f)
        print("Data saved.")

    def load_data(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as f:
                data = json.load(f)
                self.customers = {cid: Customer.from_dict(cust) for cid, cust in data.items()}
        else:
            self.customers = {}


def main():
    crm = CRMSystem()

    while True:
        print("\n--- CRM MENU ---")
        print("1. Add Customer")
        print("2. View Customers")
        print("3. Search Customer")
        print("4. Update Customer")
        print("5. Delete Customer")
        print("6. Save and Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            cid = input("Customer ID: ")
            name = input("Name: ")
            email = input("Email: ")
            phone = input("Phone: ")
            crm.add_customer(Customer(cid, name, email, phone))

        elif choice == "2":
            crm.view_customers()

        elif choice == "3":
            cid = input("Enter Customer ID to search: ")
            crm.search_customer(cid)

        elif choice == "4":
            cid = input("Enter Customer ID to update: ")
            name = input("New Name (leave blank to skip): ")
            email = input("New Email (leave blank to skip): ")
            phone = input("New Phone (leave blank to skip): ")
            crm.update_customer(cid, name or None, email or None, phone or None)

        elif choice == "5":
            cid = input("Enter Customer ID to delete: ")
            crm.delete_customer(cid)

        elif choice == "6":
            crm.save_data()
            print("Exiting CRM. Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
