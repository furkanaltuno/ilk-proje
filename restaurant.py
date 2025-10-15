__author__ = "8410654, Altun"

import csv

# Here, we define that the user can terminate by typing "exit."
EXIT_COMMAND = "exit"
#Directory where the generated invoices will be saved
BILL_DIRECTORY = "bills/"

#Here, we define a class to categorize the menus
class Product:
    '''
    Represents a product in the restaurant menu.
    Each product has a name, price, type, and category.
    '''
    def __init__(self, name, price, typ, categorie):
        """
        Initializes a Product object.

        Parameters:
        name : The name of the product (e.g., "CHEESE-BURGER").
        price : The price of the product (e.g., 10.0).
        typ : The type of the product (e.g., "main").
        categorie : The category of the product (e.g., "beef").
        """
        self.name = name
        self.price = price
        self.typ = typ
        self.categorie = categorie
    #With the str variable, the menu is presented to the user 
    #in an aesthetic and understandable format
    def __str__(self):
        """
        Returns a string representation of the product.

        Example:
        "CHEESE-BURGER - 10 EUR (main, beef)"

        Returns:
        str: Formatted string with product details.
        """
        return f"{self.name} - {self.price} EUR ({self.typ}, {self.categorie})"


class Order:
    """
    Represents an individual order in the restaurant system.
    Each order is associated with a product and may include special requests.
    The total cost is calculated based on the product price and additional cost for special requests.
    """
    def __init__(self, product, special_request=""):
        """
        Initializes an order with a product and an optional special request.
        
        Parameters:
        product : The product being ordered.
        special_request : Any additional request (e.g., "extra cheese").Default is an empty string
        """
        self.special_request = special_request
        #For additional requests
        self.product = product 
        #Adding something extra to the order causes the price to increase by 1 euro.
        self.additional_cost = 1 if special_request else 0  

    def total_price(self):
        '''
        Calculates the total price of the order.
        The total is the sum of the base price of the product and the additional 
        cost for special requests.
        '''
        return self.product.price + self.additional_cost

    def __str__(self):
        '''
        Provides the string representation of the order.
        Includes the product name, any special requests, and the total price.
        '''
        request = f" ({self.special_request})" if self.special_request else ""
        return f"{self.product.name}{request}: {self.total_price()} EUR"


class Table:
    """
    Represents a table in the restaurant system.
    Each table keeps track of its orders and calculates the total cost.
    """
    def __init__(self, table_number):
        """
        Initializes a Table object.

        Parameters:
        table_number : The identifier for the table (e.g., "Table 1").
        """
        self.table_number = table_number
        self.orders = []

    def add_order(self, order):
        """
        Adds an order to the table.

        Parameters:
        order : The order to be added to the table.
        """
        self.orders.append(order)

    def remove_order(self, order_index):
        """
        Removes an order from the table based on its index.

        Parameters:
        order_index (int): The index of the order to remove.
        """
        # Checks whether the entered 
        # index is valid and removes the order accordingly
        if 0 <= order_index < len(self.orders):
            self.orders.pop(order_index)

    def calculate_total(self):
        """
        Calculates the total cost of all orders for the table.

        Returns:
        float: The total cost of all orders.
        """
        return sum(order.total_price() for order in self.orders)

    def __str__(self):
        """
        Provides a string representation of the table's orders and total cost.

        Example:
        "Table 1 Orders:\n1. CHEESE-BURGER (extra cheese): 11 EUR\nTotal: 11 EUR"

        Returns:
        str: The formatted string representation of the table's orders and total cost.
        """
        #  If there is a special request, it is added to the formatted string.
        # otherwise, it is left blank
        order_list = "\n".join([f"{i + 1}. {order}" for i, order in enumerate(self.orders)])
        return f"Table {self.table_number} Orders:\n{order_list}\nTotal: {self.calculate_total()} EUR"


# Main Program
class RestaurantSystem:
    """
    Represents the main system to manage the restaurant's operations.
    Handles menu loading, order management, and bill generation.
    """
    def __init__(self, food_file):
        """
        Initializes the RestaurantSystem with a menu loaded from a CSV file.

        Parameters:
        food_file (str): The path to the CSV file containing the menu items.
        """
        #The menu is loaded from the specified file
        self.menu = self.load_menu(food_file)
        #And it is added to this empty set
        self.tables = {}

    def load_menu(self, food_file):
        """
        Loads the menu items from a CSV file.

        Parameters:
        food_file : The path to the CSV file containing the menu items.

        Returns:
        dict: A dictionary where the keys are product names and values are Product objects.
        """
        #An empty dictionary is created to store the products in the menu
        menu = {}
        # The file is opened.
        with open(food_file, mode="r") as file:
            reader = csv.DictReader(file, delimiter=';')
            #Each row in the CSV file is processed as a row dictionary
            for row in reader:
                #The try block used here is to prevent lines that could cause errors
                try:
                    name = row['name'].strip()
                    price = float(row['price'].replace(',', '.'))
                    typ = row['typ'].strip()
                    categorie = row['categorie'].strip()
                    menu[name] = Product(name, price, typ, categorie)
                except ValueError:
                    print(f"Skipping invalid row: {row}")
        return menu

    def show_menu(self):
        """
        Displays the restaurant menu to the console.
        """
        # The menu title is displayed on the screen
        print("\nMenu:")
        # Iterates through the products in the menu one by one using a loop
        for name, product in self.menu.items():
            print(product)

    def take_order(self, table_number):
        #If the table number is not registered in the system, create and add a new table.
        if table_number not in self.tables:
            self.tables[table_number] = Table(table_number)
        #Displays the menu to the user
        self.show_menu()
        #Requests a product name from the user
        product_name = input("Enter product name (or type 'exit' to stop): ").strip()
        #In this loop, the iteration continues until 
        # the user enters a product name or types "exit" to exit.
        while product_name.lower() != EXIT_COMMAND:
            #Here, it is also checked whether the product is in the menu
            if product_name in self.menu:
                special_request = input("Any special request? (Leave blank if none): ").strip()
                order = Order(self.menu[product_name], special_request)
                self.tables[table_number].add_order(order)
                print(f"Added: {order}\n")
            else:
                print("Product not found in menu. Try again.")

            product_name = input("Enter product name (or type 'exit' to stop): ").strip()

    def show_table_orders(self, table_number):
        """
        Displays the orders for a specific table.

        Parameters:
        table_number (str): The table number whose orders are to be displayed.
        """
        #If the table number is registered in the system, print the table's orders on the screen
        if table_number in self.tables:
            print(self.tables[table_number])
        else:
            print(f"No orders for Table {table_number} yet.")

    def remove_order(self, table_number):
        """
        Removes an order from a specific table.

        Parameters:
        table_number : The table number whose order is to be removed.
        """
        # Checks if table_number is a registered table in the system.
        if table_number in self.tables:
            #By calling the show_table_orders function, the current orders for the table are displayed on the screen
            self.show_table_orders(table_number)
            #The try block safely executes a part of the program that might cause an error
            try:
                # Since lists start from zero, the user's input starting from 1 is converted to a 0-based index
                order_index = int(input("Enter the order number to remove: ")) - 1
                #This operation removes the order at the specified index from the order list.
                self.tables[table_number].remove_order(order_index)
                print("Order removed successfully.")
            #To prevent the program from crashing
            except (ValueError, IndexError):
                print("Invalid order number.")
        else:
            print(f"No orders for Table {table_number}.")

    def generate_bill(self, table_number):
        """
        Generates a bill for a specific table and saves it to a file.

        Parameters:
        table_number : The table number whose bill is to be generated.
        """
        # Checks whether the directory exists.
        if table_number in self.tables:
            # Imports the os module to save files properly.
            # Without this, we would have to save each invoice manually
            import os
            #Used to create the directory where invoices will be saved
            os.makedirs(BILL_DIRECTORY, exist_ok=True)
            #Keeps all the orders for this table.
            table = self.tables[table_number]
            #Converts the table's orders into a readable format
            bill_content = str(table)
            file_name = f"{BILL_DIRECTORY}table_{table_number}_bill.txt"
            #Opens or creates a file with the name file_name
            with open(file_name, mode="w") as file:
                #Writes the invoice content (bill_content) to a file
                file.write(bill_content)

            print(f"Bill generated: {file_name}")
        else:
            print(f"No orders for Table {table_number}.")


# Running the system
def main():
    """
    Main function to run the restaurant system.
    Displays a menu of options and executes user commands.
    """
    restaurant = RestaurantSystem("food.csv")
    #The items that should be on the main screen are being displayed 
    while True:
        print("\n--- Restaurant System ---")
        print("1. Take Order")
        print("2. Show Table Orders")
        print("3. Remove Order")
        print("4. Generate Bill")
        print("5. Exit")

        choice = input("Choose an option: ").strip()
        #With the "if elif else" statements here,
        #we ensure that the table number is asked first after each selection.
        if choice == "1":
            table_number = input("Enter table number: ").strip()
            restaurant.take_order(table_number)
        elif choice == "2":
            table_number = input("Enter table number: ").strip()
            restaurant.show_table_orders(table_number)
        elif choice == "3":
            table_number = input("Enter table number: ").strip()
            restaurant.remove_order(table_number)
        elif choice == "4":
            table_number = input("Enter table number: ").strip()
            restaurant.generate_bill(table_number)
        #To allow the user to go back at any time.
        elif choice == "5":
            print("Exiting the system. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()