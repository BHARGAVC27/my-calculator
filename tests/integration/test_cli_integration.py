"""
Integration Tests - CLI + Calculator Working Together
"""
import pytest
from click.testing import CliRunner
from src.cli import calculate

class TestCLIIntegration:
	"""Test CLI application integrating with calculator module"""

	def run_cli(self, *args):
		"""Helper method to run CLI and capture output using Click's test runner"""
		runner = CliRunner()
		result = runner.invoke(calculate, args)
		return result

	def test_cli_add_integration(self):
		"""Test CLI can perform addition"""
		result = self.run_cli('add', '5', '3')
		assert result.exit_code == 0
		assert result.output.strip() == '8'

	def test_cli_multiply_integration(self):
		"""Test CLI can perform multiplication"""
		result = self.run_cli('multiply', '4', '7')
		assert result.exit_code == 0
		assert result.output.strip() == '28'

	def test_cli_divide_integration(self):
		"""Test CLI can perform division"""
		result = self.run_cli('divide', '15', '3')
		assert result.exit_code == 0
		assert result.output.strip() == '5'

	def test_cli_sqrt_integration(self):
		"""Test CLI can perform square root"""
		result = self.run_cli('sqrt', '16')
		assert result.exit_code == 0
		assert result.output.strip() == '4'

	def test_cli_error_handling_integration(self):
		"""Test CLI properly handles calculator errors"""
		result = self.run_cli('divide', '10', '0')
		assert result.exit_code == 1
		assert 'Cannot divide by zero' in result.output

	def test_cli_invalid_operation_integration(self):
		"""Test CLI handles invalid operations"""
		result = self.run_cli('invalid', '1', '2')
		assert result.exit_code == 1
		assert 'Unknown operation' in result.output

	def test_cli_missing_operand_integration(self):
		"""Test CLI handles missing second operand for two-operand operations"""
		result = self.run_cli('add', '5')
		assert result.exit_code == 1
		assert "Operation 'add' requires two numbers" in result.output

	def test_cli_power_integration(self):
		"""Test CLI can perform power operations"""
		result = self.run_cli('power', '2', '3')
		assert result.exit_code == 0
		assert result.output.strip() == '8'

	def test_cli_subtract_integration(self):
		"""Test CLI can perform subtraction"""
		result = self.run_cli('subtract', '10', '3')
		assert result.exit_code == 0
		assert result.output.strip() == '7'

	def test_cli_sqrt_negative_integration(self):
		"""Test CLI handles square root of negative number"""
		result = self.run_cli('sqrt', '--', '-4')
		assert result.exit_code == 1
		assert 'Cannot take square root of a negative number' in result.output

	def test_cli_multiply_non_integer_result_integration(self):
		"""Test CLI formats non-integer results properly"""
		result = self.run_cli('divide', '10', '3')
		assert result.exit_code == 0
		assert result.output.strip() == '3.33'

class TestCalculatorModuleIntegration:
	"""Test calculator module functions work together"""

	def test_chained_operations(self):
		"""Test using results from one operation in another"""
		from src.calculator import add, multiply, divide
		# Calculate (5 + 3) * 2 / 4
		step1 = add(5, 3) # 8
		step2 = multiply(step1, 2) # 16
		step3 = divide(step2, 4) # 4
		assert step3 == 4.0

	def test_complex_calculation_integration(self):
		"""Test complex calculation using multiple functions"""
		from src.calculator import power, sqrt, add
		# Calculate sqrt(3^2 + 4^2) = 5 (Pythagorean theorem)
		a_squared = power(3, 2) # 9
		b_squared = power(4, 2) # 16
		sum_squares = add(a_squared, b_squared) # 25
		hypotenuse = sqrt(sum_squares) # 5
		assert hypotenuse == 5.0