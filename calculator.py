import re
from datetime import datetime


class Calculator:

    def __init__(self):
        self.history = []
        self.history_file = "history.txt"

    # ---------------- Arithmetic Operations ---------------- #

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero.")
        return a / b

    def modulus(self, a, b):
        if b == 0:
            raise ValueError("Cannot perform modulus with zero.")
        return a % b

    def power(self, a, b):
        return a ** b

    def square_root(self, a):
        if a < 0:
            raise ValueError("Square root of negative number is not possible.")
        return a ** 0.5

    # ---------------- Parsing ---------------- #

    def parse_expression(self, expression):

        expression = expression.replace(" ", "")

        # sqrt(25)
        sqrt_pattern = r"^sqrt\((-?\d+(\.\d+)?)\)$"

        match = re.match(sqrt_pattern, expression, re.IGNORECASE)

        if match:
            number = float(match.group(1))
            return ("sqrt", number, None)

        # 5+6
        pattern = r"^(-?\d+(\.\d+)?)([\+\-\*/%\^])(-?\d+(\.\d+)?)$"

        match = re.match(pattern, expression)

        if not match:
            raise ValueError("Invalid Expression")

        a = float(match.group(1))
        operator = match.group(3)
        b = float(match.group(4))

        return (operator, a, b)

    # ---------------- Dispatcher ---------------- #

    def perform_operation(self, expression):

        operator, a, b = self.parse_expression(expression)

        if operator == "+":
            result = self.add(a, b)

        elif operator == "-":
            result = self.subtract(a, b)

        elif operator == "*":
            result = self.multiply(a, b)

        elif operator == "/":
            result = self.divide(a, b)

        elif operator == "%":
            result = self.modulus(a, b)

        elif operator == "^":
            result = self.power(a, b)

        elif operator == "sqrt":
            result = self.square_root(a)

        else:
            raise ValueError("Unsupported Operator")

        return result

    # ---------------- History ---------------- #

    def add_history(self, expression, result):

        entry = f"{datetime.now()} | {expression} = {result}"

        self.history.append(entry)

        with open(self.history_file, "a") as file:
            file.write(entry + "\n")

    def show_history(self):

        if not self.history:
            print("\nNo history available.\n")
            return

        print("\n------ History ------")

        for item in self.history:
            print(item)

        print("---------------------\n")

    def clear_history(self):

        self.history.clear()

        open(self.history_file, "w").close()

        print("History Cleared.")

    # ---------------- Main Loop ---------------- #

    def run(self):

        while True:

            expression = input("\nEnter Expression : ").strip()

            if expression.lower() == "exit":
                print("Thank you for using Calculator.")
                break

            elif expression.lower() == "history":
                self.show_history()
                continue

            elif expression.lower() == "clear":
                self.clear_history()
                continue

            try:

                result = self.perform_operation(expression)

                print("Result :", result)

                self.add_history(expression, result)

            except Exception as e:
                print("Error :", e)


if __name__ == "__main__":

    calculator = Calculator()

    calculator.run()