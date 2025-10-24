# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall perform addition of two floating-point numbers, return and store the sum (FR-001).",
      "The system shall perform subtraction of two floating-point numbers, return and store the difference (FR-002).",
      "The system shall perform multiplication of two floating-point numbers, return and store the product (FR-003).",
      "The system shall perform division of two floating-point numbers, return and store the quotient, and raise ValueError when the divisor (b) is 0 (FR-004).",
      "The system shall maintain the current calculation result by storing the result of the last performed operation and providing a method to retrieve it (FR-005).",
      "The system shall provide functionality to reset the calculator state by setting the stored result to 0.0 upon user selection of the clear option (FR-006).",
      "The system shall display a menu with available operations (Addition, Subtraction, Multiplication, Division, Clear, Exit) and the current result (FR-007).",
      "The system shall handle user menu selection (accept choices 1-6) and floating-point number input, validating input format and handling invalid entries (FR-008).",
      "The system shall execute selected operations, get two numbers from the user, perform the operation, and display the result in the format 'num1 operator num2 = result' (FR-009).",
      "The system shall manage application startup (display welcome message, enter main loop), continuously display the menu until exit is selected, and gracefully terminate with a goodbye message (FR-010)."
    ],
    "non_functional_requirements": [
      "Operations shall complete within 1 second (Performance).",
      "The application shall not exceed 50MB of RAM (Performance).",
      "The application shall start within 3 seconds (Performance).",
      "The system shall handle all input errors gracefully without crashing (Reliability).",
      "Arithmetic operations shall maintain floating-point precision (Reliability).",
      "The system shall continue operation after handling errors (Reliability).",
      "Menu options shall be clearly labeled and numbered (Usability).",
      "The system shall provide immediate feedback for all user actions (Usability).",
      "Error messages shall be clear and informative (Usability).",
      "Users shall be able to return to the main menu after each operation (Usability).",
      "The application shall follow object-oriented design principles (Maintainability).",
      "Business logic shall be separated from the user interface (Maintainability).",
      "Code shall include appropriate comments and documentation (Maintainability)."
    ],
    "constraints": [
      "The application is limited to basic arithmetic operations (addition, subtraction, multiplication, division).",
      "There is no support for complex mathematical functions.",
      "It is a single-user application (no concurrent usage).",
      "There is no data persistence between application sessions.",
      "The system is limited to floating-point number precision.",
      "The application must run on cross-platform environments (Windows, macOS, Linux).",
      "The application requires a Python 3.x runtime environment.",
      "The interface must be a command-line terminal/console."
    ],
    "uml_entities": [
      {
        "name": "Calculator",
        "attributes": [
          "result: float"
        ],
        "methods": [
          "__init__()",
          "add(a: float, b: float): float",
          "subtract(a: float, b: float): float",
          "multiply(a: float, b: float): float",
          "divide(a: float, b: float): float",
          "getResult(): float",
          "clear(): void"
        ]
      },
      {
        "name": "CalculatorUI",
        "attributes": [
          "calculator: Calculator"
        ],
        "methods": [
          "__init__()",
          "start(): void",
          "showMenu(): void",
          "getNumberInput(prompt: str): float",
          "performCalculation(choice: str): void"
        ]
      }
    ],
    "relationships": [
      {
        "from": "CalculatorUI",
        "to": "Calculator",
        "type": "aggregation",
        "label": "uses"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "CalculatorUI",
          "type": "boundary"
        },
        {
          "name": "Calculator",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "CalculatorUI",
          "message": "start_application()"
        },
        {
          "order": 2,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "display_welcome_message()"
        },
        {
          "order": 3,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "getResult()"
        },
        {
          "order": 4,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return current_result"
        },
        {
          "order": 5,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "showMenu(current_result)"
        },
        {
          "order": 6,
          "from": "User",
          "to": "CalculatorUI",
          "message": "select_operation('1' for Addition)"
        },
        {
          "order": 7,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "getNumberInput('Enter first number:')"
        },
        {
          "order": 8,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enter_number(10.0)"
        },
        {
          "order": 9,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "getNumberInput('Enter second number:')"
        },
        {
          "order": 10,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enter_number(5.0)"
        },
        {
          "order": 11,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "add(10.0, 5.0)"
        },
        {
          "order": 12,
          "from": "Calculator",
          "to": "Calculator",
          "message": "calculate_sum_and_store_result()"
        },
        {
          "order": 13,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return sum (15.0)"
        },
        {
          "order": 14,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "display_calculation_result('10.0 + 5.0 = 15.0')"
        },
        {
          "order": 15,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "getResult()"
        },
        {
          "order": 16,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return current_result (15.0)"
        },
        {
          "order": 17,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "showMenu(current_result)"
        },
        {
          "order": 18,
          "from": "User",
          "to": "CalculatorUI",
          "message": "select_operation('6' for Exit)"
        },
        {
          "order": 19,
          "from": "CalculatorUI",
          "to": "CalculatorUI",
          "message": "display_goodbye_message()"
        },
        {
          "order": 20,
          "from": "CalculatorUI",
          "to": "User",
          "message": "terminate_application()"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "End User",
          "alias": "A_USER"
        }
      ],
      "system_boundary": {
        "name": "Calculator Application",
        "use_cases": [
          {
            "name": "Start Application",
            "alias": "UC_START"
          },
          {
            "name": "View Main Menu",
            "alias": "UC_MENU"
          },
          {
            "name": "Perform Addition",
            "alias": "UC_ADD"
          },
          {
            "name": "Perform Subtraction",
            "alias": "UC_SUB"
          },
          {
            "name": "Perform Multiplication",
            "alias": "UC_MUL"
          },
          {
            "name": "Perform Division",
            "alias": "UC_DIV"
          },
          {
            "name": "Clear Calculator State",
            "alias": "UC_CLEAR"
          },
          {
            "name": "Exit Application",
            "alias": "UC_EXIT"
          }
        ]
      },
      "associations": [
        {
          "from": "A_USER",
          "to": "UC_START"
        },
        {
          "from": "A_USER",
          "to": "UC_MENU"
        },
        {
          "from": "A_USER",
          "to": "UC_ADD"
        },
        {
          "from": "A_USER",
          "to": "UC_SUB"
        },
        {
          "from": "A_USER",
          "to": "UC_MUL"
        },
        {
          "from": "A_USER",
          "to": "UC_DIV"
        },
        {
          "from": "A_USER",
          "to": "UC_CLEAR"
        },
        {
          "from": "A_USER",
          "to": "UC_EXIT"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-7f13e650/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-7f13e650/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
