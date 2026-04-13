class Beverage:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class VendingMachine:
    def __init__(self):
        # Create 6 beverage objects
        self.beverages = [
            Beverage("Water", 1.00),
            Beverage("Soda", 1.50),
            Beverage("Juice", 2.00),
            Beverage("Tea", 1.25),
            Beverage("Coffee", 1.75),
            Beverage("Sports Drink", 2.25)
        ]

    def display_menu(self):
        print("\nVending Machine Menu")
        for i, beverage in enumerate(self.beverages, start=1):
            print(f"{i}. {beverage.name} - ${beverage.price:.2f}")

    def run(self):
        # Infinite loop (machine never stops)
        while True:
            self.display_menu()

            choice = input("Select a beverage by number: ")

            # Validate selection
            if not choice.isdigit():
                print("Invalid selection.")
                continue

            choice = int(choice)

            if choice < 1 or choice > 6:
                print("Invalid selection.")
                continue

            selected_beverage = self.beverages[choice - 1]

            # Ask for money
            money_input = input(f"Insert money for {selected_beverage.name}: ")

            try:
                money = float(money_input)
            except ValueError:
                print("Invalid money amount.")
                continue

            # Process payment
            if money < selected_beverage.price:
                difference = selected_beverage.price - money
                print(f"Not enough money. Please add ${difference:.2f}.")
            elif money == selected_beverage.price:
                print(f"Dispensing {selected_beverage.name}.")
            else:
                change = money - selected_beverage.price
                print(f"Dispensing {selected_beverage.name}. Your change is ${change:.2f}.")


# Run the vending machine
machine = VendingMachine()
machine.run()