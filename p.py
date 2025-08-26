class Dmart:
    def __init__(self, products=None):
        self.products = products or []
    
    def display(self, items, header):
        print(f"\n{header}")
        for item in items:
            print(f"- {item}")
    
    def display_categories(self):
        categories = [category for category, _ in self.products]
        self.display(categories, "Available Categories:")
    
    def display_products(self):
        
        category = input("\nEnter category name: ")
        products = next((products for cat, products in self.products if cat == category), [])
        self.display(products, f"Products in {category}:") 
    
    def purchase_product(self):
        product_name = input("\nEnter product name: ")
        found_product = any(product_name in products for _, products in self.products)
        print(f"You purchased {product_name}.") 
        
    def return_product(self):
        product_name = input("\nEnter product name: ")
        found_product = any(product_name in products for _, products in self.products)
        print(f"You returned {product_name}.")


if __name__ == '__main__':
    products = [
        ("Groceries", ["Rice", "Wheat", "Sugar", "Oil", "Salt"]),
        ("Electronics", ["Mobile", "Laptop", "Headphones", "TV", "Camera"]),
        ("Clothing", ["Shirt", "Pants", "Jacket", "T-Shirt", "Saree"]),
        ("Beauty Products", ["Cream", "Perfume", "Shampoo", "Lotion", "Soap"]),
        ("Home Appliances", ["Mixer", "Fridge", "Microwave", "Washing Machine", "Air Cooler"])
    ]
    
    store = Dmart(products)

    while True:
        print('''\n+++ Welcome to Dmart +++ 
1. View Categories
2. View Products in Category
3. Purchase Product
4. Return Product
5. Exit''')

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue
        
        if choice == 1:
            store.display_categories()
        elif choice == 2:
            store.display_products()
        elif choice == 3:
            store.purchase_product()
        elif choice == 4:
            store.return_product()
        elif choice == 5:
            print("Thank you for shopping at Dmart!")
            break
        else:
            print("Invalid choice. Please try again!")
