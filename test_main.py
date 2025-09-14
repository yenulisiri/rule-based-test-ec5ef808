import unittest
from unittest.mock import patch, MagicMock
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_floats(self):
        result = self.calculator.add(2.5, 3.7)
        self.assertEqual(result, 6.2)
        self.assertEqual(self.calculator.getResult(), 6.2)

    def test_add_zero_and_negative_float(self):
        result = self.calculator.add(0.0, -5.1)
        self.assertEqual(result, -5.1)
        self.assertEqual(self.calculator.getResult(), -5.1)

    def test_subtract_positive_floats(self):
        result = self.calculator.subtract(10.5, 5.2)
        self.assertEqual(result, 5.3)
        self.assertEqual(self.calculator.getResult(), 5.3)

    def test_subtract_negative_from_positive(self):
        result = self.calculator.subtract(10.0, -5.0)
        self.assertEqual(result, 15.0)
        self.assertEqual(self.calculator.getResult(), 15.0)

    def test_multiply_positive_floats(self):
        result = self.calculator.multiply(2.5, 4.0)
        self.assertEqual(result, 10.0)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_multiply_positive_and_negative(self):
        result = self.calculator.multiply(5.0, -2.0)
        self.assertEqual(result, -10.0)
        self.assertEqual(self.calculator.getResult(), -10.0)

    def test_divide_valid(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-10.0, 2.0)
        self.assertEqual(result, -5.0)
        self.assertEqual(self.calculator.getResult(), -5.0)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero.")

    def test_get_result(self):
        self.calculator.add(5.0, 3.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_clear(self):
        self.calculator.add(5.0, 3.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

class TestCalculatorUI(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '10.0', '5.0', '6'])
    @patch('builtins.print')
    def test_add_operation_from_menu(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("10.0 + 5.0 = 15.0")

    @patch('builtins.input', side_effect=['2', '10.0', '5.0', '6'])
    @patch('builtins.print')
    def test_subtract_operation_from_menu(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("10.0 - 5.0 = 5.0")

    @patch('builtins.input', side_effect=['3', '10.0', '5.0', '6'])
    @patch('builtins.print')
    def test_multiply_operation_from_menu(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("10.0 * 5.0 = 50.0")

    @patch('builtins.input', side_effect=['4', '10.0', '5.0', '6'])
    @patch('builtins.print')
    def test_divide_operation_from_menu(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("10.0 / 5.0 = 2.0")

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('builtins.print')
    def test_clear_operation_from_menu(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Calculator cleared.")
        self.assertEqual(self.calculator.getResult(), 0.0)

    @patch('builtins.input', side_effect=['6'])
    @patch('builtins.print')
    def test_exit_operation_from_menu(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Goodbye!")

    @patch('builtins.input', side_effect=['4', '10.0', '0.0', '6'])
    @patch('builtins.print')
    def test_divide_by_zero_from_menu(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Error: Cannot divide by zero.")

    @patch('builtins.input', side_effect=['1', 'abc', '10.0', '5.0', '6'])
    @patch('builtins.print')
    def test_invalid_number_input(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Invalid input. Please enter a valid number.")

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('builtins.print')
    def test_invalid_menu_choice(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Invalid choice. Please select an option between 1 and 6.")

    @patch('builtins.input', side_effect=['1', '10.0', '5.0', '1', '20.0', '10.0', '6'])
    @patch('builtins.print')
    def test_multiple_operations(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("10.0 + 5.0 = 15.0")
        mock_print.assert_any_call("20.0 + 10.0 = 30.0")

    @patch('builtins.input', side_effect=['5','1','10.5', '5.2', '6'])
    @patch('builtins.print')
    def test_reset_and_add(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_any_call("Calculator cleared.")
        mock_print.assert_any_call("10.5 + 5.2 = 15.7")