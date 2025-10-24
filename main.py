class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def __init__(self):
        self.result = 0.0
        print("Calculator: Initialized with result 0.0.")
    def add(self, a: float, b: float) -> float:
        self.result = a + b
        print(f"Calculator: Added {a} + {b} = {self.result}")
        return self.result
    def subtract(self, a: float, b: float) -> float:
        self.result = a - b
        print(f"Calculator: Subtracted {a} - {b} = {self.result}")
        return self.result
    def multiply(self, a: float, b: float) -> float:
        self.result = a * b
        print(f"Calculator: Multiplied {a} * {b} = {self.result}")
        return self.result
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            print("Reliability: Error handled - division by zero attempt.")
            raise ValueError("FR-004: Cannot divide by zero.")
        self.result = a / b
        print(f"Calculator: Divided {a} / {b} = {self.result}")
        return self.result
    def getResult(self) -> float:
        return self.result
    def clear(self) -> None:
        self.result = 0.0
        print("Calculator: State cleared. Result reset to 0.0.")

class CalculatorUI:
    def __init__(self, calculator: Calculator=None, uses=None):
        self.calculator = calculator
        self.uses = uses
    def __init__(self):
                self.result = 0.0
            def add(self, a: float, b: float) -> float: return a + b
            def subtract(self, a: float, b: float) -> float: return a - b
            def multiply(self, a: float, b: float) -> float: return a * b
            def divide(self, a: float, b: float) -> float: 
                if b == 0: raise ValueError("Cannot divide by zero.")
                return a / b
            def getResult(self) -> float: return self.result
            def clear(self) -> None: self.result = 0.0
        def __init__(self):
            self.calculator = Calculator()
            print("CalculatorUI: Initialized, ready to start.")
    def start(self) -> None:
        print("\nFR-010: Welcome to the Command-Line Calculator!")
        running = True
        while running:
            current_result = self.calculator.getResult()
            self.showMenu(current_result)
            choice = input("Enter your choice (1-6): ").strip()
            if choice == '6':
                running = False
                print("FR-010: Exiting application. Goodbye!")
            elif choice == '5':
                self.calculator.clear()
            elif choice in ['1', '2', '3', '4']:
                self.performCalculation(choice)
            else:
                print("FR-008: Invalid choice. Please enter a number between 1 and 6.")
                print("Reliability: Continuing operation after invalid input.")
            print("-" * 40) # Separator for readability
    def showMenu(self, current_result: float) -> None:
        print("\n--- Calculator Menu ---")
        print(f"Current Result: {current_result:.2f}")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Clear Result (FR-006)")
        print("6. Exit (FR-010)")
        print("-----------------------")
    def getNumberInput(self, prompt: str) -> float:
        while True:
            try:
                value = float(input(prompt))
                return value
            except ValueError:
                print("FR-008: Invalid input. Please enter a valid floating-point number.")
                print("Reliability: Continuing operation after input error.")
    def performCalculation(self, choice: str) -> None:
        num1 = self.getNumberInput("Enter first number: ")
        num2 = self.getNumberInput("Enter second number: ")
        result: Optional[float] = None
        operator: str = ""
        try:
            if choice == '1':
                result = self.calculator.add(num1, num2)
                operator = "+"
            elif choice == '2':
                result = self.calculator.subtract(num1, num2)
                operator = "-"
            elif choice == '3':
                result = self.calculator.multiply(num1, num2)
                operator = "*"
            elif choice == '4':
                result = self.calculator.divide(num1, num2)
                operator = "/"
            if result is not None:
                print(f"FR-009: {num1:.2f} {operator} {num2:.2f} = {result:.2f}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
        finally:
            print("Operation complete. Returning to main menu.")

if __name__ == "__main__":
    calculator = Calculator()
    try:
        calculator_ui = CalculatorUI(calculator)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator') and getattr(calculator_ui, 'calculator', None) is None:
        setattr(calculator_ui, 'calculator', calculator)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()

