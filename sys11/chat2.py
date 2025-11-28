import random

class RestaurantChatbot:
    def __init__(self):
        self.menu = {
            "Pizza": 8.99,
            "Burger": 5.49,
            "Pasta": 7.99,
            "Salad": 4.99,
            "Ice Cream": 2.99
        }
        self.orders = []

    def greet(self):
        print(" Hello! I am your Restaurant Assistant Chatbot.")
        print("I can help you view the menu and place your order.\n")

    def show_menu(self):
        print("\n Menu:")
        for i, (item, price) in enumerate(self.menu.items(), 1):
            print(f"{i}. {item} - ${price}")

    def take_order(self):
        self.show_menu()
        choice = input("Enter the item name you want to order: ")
        if choice in self.menu:
            self.orders.append(choice)
            print(f" {choice} added to your order.")
        else:
            print(" Item not found in menu. Please try again.")

    def checkout(self):
        if not self.orders:
            print(" No items in your order.")
            return
        total = sum(self.menu[item] for item in self.orders)
        print("\n Your Order Summary:")
        for item in self.orders:
            print(f"- {item} - ${self.menu[item]}")
        print(f"Total Amount: ${total:.2f}")
        print(" Thank you for your order!")

    def run(self):
        self.greet()
        while True:
            user_input = input("\nAsk Anything: ")
            if "exit" in user_input.lower():
                print(" Thank you for visiting. Have a great day!")
                break
            elif "menu" in user_input.lower():
                self.show_menu()
            elif "order" in user_input.lower():
                self.take_order()
            elif "checkout" in user_input.lower():
                self.checkout()
            else:
                print(" Sorry, I didn't understand. You can type 'menu', 'order', 'checkout', or 'exit'.")

if __name__ == "__main__":
    bot = RestaurantChatbot()
    bot.run()
