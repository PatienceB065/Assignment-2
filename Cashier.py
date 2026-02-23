class Cashier:
    def __init__(self):
        pass
    def process_coins(self):
        """Returns the total calculated from coins inserted."""
        print("Please insert coins.")
        dollars = int(input("how many large dollars?: "))
        halves = int(input("how many half dollars?: "))
        quarters = int(input("how many quarters?: "))
        nickels = int(input("how many nickels?: "))

        total = (dollars * 1.0
                 + halves * 0.5 +
                 quarters * 0.25 +
                 nickels * 0.05)
        return total
    def transaction_result(self, coins, cost):
        """Return True when the payment is accepted, or False if money is insufficient."""
        if coins < cost:
           print("Sorry that's not enough money. Money refunded.")
           return False
        change = coins - cost
        print(f"Here is your change: ${change}.")
        return True