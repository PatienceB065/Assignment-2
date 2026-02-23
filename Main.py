
import data
from Sandwich_Maker import SandwichMaker
from Cashier import Cashier

resources = data.resources
recipes = data.recipes

sandwich_maker = SandwichMaker(resources)
cashier = Cashier()

def main():
    running = True

    while running:
        choice = input("What would you like? (small/ medium/ large/ off/ report): ").lower()

        if choice == "off":
            running = False
            continue

        if choice == "report":
            print(f"Bread: {sandwich_maker.machine_resources['bread']} slice(s)")
            print(f"Ham: {sandwich_maker.machine_resources['ham']} slice(s)")
            print(f"Cheese: {sandwich_maker.machine_resources['cheese']} ounce(s)")
            continue

        if choice in recipes:
            sandwich = recipes[choice]
            ingredients = sandwich["ingredients"]
            cost = sandwich["cost"]

            if sandwich_maker.check_resources(ingredients):
                coins = cashier.process_coins()
                if cashier.transaction_result(coins, cost):
                    sandwich_maker.make_sandwich(choice, ingredients)
            continue

if __name__ == "__main__":
    main()
