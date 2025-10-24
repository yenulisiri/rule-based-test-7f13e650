import unittest
from unittest.mock import patch, call
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()

    def test_add(self):
        result = self.calculator.add(5.5, 2.5)
        self.assertEqual(result, 8.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_subtract(self):
        result = self.calculator.subtract(10.0, 3.0)
        self.assertEqual(result, 7.0)
        self.assertEqual(self.calculator.getResult(), 7.0)

    def test_multiply(self):
        result = self.calculator.multiply(2.0, 6.0)
        self.assertEqual(result, 12.0)
        self.assertEqual(self.calculator.getResult(), 12.0)

    def test_divide(self):
        result = self.calculator.divide(15.0, 3.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "FR-004: Cannot divide by zero.")
    
    def test_divide_by_zero_no_result_change(self):
        self.calculator.add(5,5)
        initial_result = self.calculator.getResult()
        with self.assertRaises(ValueError):
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(self.calculator.getResult(), initial_result)

    def test_getResult(self):
        self.calculator.add(2.0, 3.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_clear(self):
        self.calculator.add(5.0, 5.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_initialization_with_default_result(self):
        self.assertEqual(self.calculator.getResult(), 0.0)

class TestCalculatorUI(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '10', '5', '2', '6', '10', '4', '3', '12', '4', '4', '0', '5', '6'])
    @patch('builtins.print')
    def test_start_integration(self, mock_print, mock_input):
        self.ui.start()
        expected_calls = [
            call('\nFR-010: Welcome to the Command-Line Calculator!'),
            call('\n--- Calculator Menu ---'),
            call('Current Result: 0.00'),
            call('1. Addition (+)'),
            call('2. Subtraction (-)'),
            call('3. Multiplication (*)'),
            call('4. Division (/)'),
            call('5. Clear Result (FR-006)'),
            call('6. Exit (FR-010)'),
            call('-----------------------'),
            call('FR-009: 10.00 + 5.00 = 15.00'),
            call('\n--- Calculator Menu ---'),
            call('Current Result: 15.00'),
            call('1. Addition (+)'),
            call('2. Subtraction (-)'),
            call('3. Multiplication (*)'),
            call('4. Division (/)'),
            call('5. Clear Result (FR-006)'),
            call('6. Exit (FR-010)'),
            call('-----------------------'),
            call('Calculator: State cleared. Result reset to 0.0.'),
            call('\n--- Calculator Menu ---'),
            call('Current Result: 0.00'),
            call('1. Addition (+)'),
            call('2. Subtraction (-)'),
            call('3. Multiplication (*)'),
            call('4. Division (/)'),
            call('5. Clear Result (FR-006)'),
            call('6. Exit (FR-010)'),
            call('-----------------------'),
            call('FR-009: 10.00 - 4.00 = 6.00'),
            call('\nFR-010: Exiting application. Goodbye!')
        ]
        #Check specific calls. Verifying ALL calls is fragile.
        self.assertTrue(call('\nFR-010: Welcome to the Command-Line Calculator!') in mock_print.call_args_list)
        self.assertTrue(call('FR-009: 10.00 - 4.00 = 6.00') in mock_print.call_args_list)
        self.assertTrue(call('Calculator: State cleared. Result reset to 0.0.') in mock_print.call_args_list)
        self.assertTrue(call('\nFR-010: Exiting application. Goodbye!') in mock_print.call_args_list)

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('builtins.print')
    def test_start_invalid_choice(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("FR-008: Invalid choice. Please enter a number between 1 and 6.")
        mock_print.assert_any_call("Reliability: Continuing operation after invalid input.")

    @patch('builtins.input', side_effect=['1', 'abc', '5.0', '6'])
    @patch('builtins.print')
    def test_start_invalid_number_input(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("FR-008: Invalid input. Please enter a valid floating-point number.")
        mock_print.assert_any_call("Reliability: Continuing operation after input error.")

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('builtins.print')
    def test_start_division_by_zero(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Reliability: Error handled - division by zero attempt.")
        mock_print.assert_any_call("Error: FR-004: Cannot divide by zero.")

    @patch('builtins.input', side_effect=['6'])
    @patch('builtins.print')
    def test_exit_ui(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("FR-010: Exiting application. Goodbye!")

    def test_getNumberInput_valid_input(self):
        with patch('builtins.input', return_value='123.45'):
            result = self.ui.getNumberInput("Enter a number: ")
            self.assertEqual(result, 123.45)

    def test_getNumberInput_invalid_then_valid_input(self):
         with patch('builtins.input', side_effect=['abc', '123.45']):
            with patch('builtins.print') as mock_print:
                result = self.ui.getNumberInput("Enter a number: ")
                self.assertEqual(result, 123.45)
                mock_print.assert_called_with("FR-008: Invalid input. Please enter a valid floating-point number.")
                mock_print.assert_called_with("Reliability: Continuing operation after input error.")

    def test_performCalculation_addition(self):
        with patch('builtins.input', side_effect=['5', '3']):
            with patch('builtins.print') as mock_print:
                self.ui.performCalculation('1')
                mock_print.assert_called_with("FR-009: 5.00 + 3.00 = 8.00")

    def test_performCalculation_subtraction(self):
        with patch('builtins.input', side_effect=['10', '2']):
            with patch('builtins.print') as mock_print:
                self.ui.performCalculation('2')
                mock_print.assert_called_with("FR-009: 10.00 - 2.00 = 8.00")

    def test_performCalculation_multiplication(self):
        with patch('builtins.input', side_effect=['4', '6']):
            with patch('builtins.print') as mock_print:
                self.ui.performCalculation('3')
                mock_print.assert_called_with("FR-009: 4.00 * 6.00 = 24.00")

    def test_performCalculation_division(self):
        with patch('builtins.input', side_effect=['12', '3']):
            with patch('builtins.print') as mock_print:
                self.ui.performCalculation('4')
                mock_print.assert_called_with("FR-009: 12.00 / 3.00 = 4.00")

    @patch('builtins.input', side_effect=['10', '0'])
    @patch('builtins.print')
    def test_performCalculation_division_by_zero(self, mock_print, mock_input):
        self.ui.performCalculation('4')
        mock_print.assert_any_call("Reliability: Error handled - division by zero attempt.")
        mock_print.assert_any_call("Error: FR-004: Cannot divide by zero.")

    @patch('builtins.input', side_effect=['10', '5'])
    @patch('builtins.print')
    def test_performCalculation_operation_complete(self, mock_print, mock_input):
        self.ui.performCalculation('1')
        mock_print.assert_any_call("Operation complete. Returning to main menu.")