from decimal import Decimal
import pytest
from app.engine import EmployeePay,calculate

def test_rounding_and_overtime():
    item=EmployeePay(employeeId='emp-a',components=[{'name':'Base','kind':'EARNING','amount':'1000.005'}],overtimeHours='2',standardHours='100',overtimeMultiplier='1.5',dailyRateDivisor='22',currency='INR')
    result=calculate(item)
    assert result.gross==Decimal('1030.01')
    assert result.net==Decimal('1030.01')
def test_unpaid_leave_and_deduction():
    item=EmployeePay(employeeId='emp-a',components=[{'name':'Base','kind':'EARNING','amount':'2200'},{'name':'Tax','kind':'TAX','amount':'100'}],unpaidLeaveDays='1',dailyRateDivisor='22',standardHours='160',overtimeMultiplier='1.5',currency='INR')
    result=calculate(item)
    assert result.deductions==Decimal('200.00')
    assert result.net==Decimal('2000.00')
def test_rejects_negative_or_excess_deduction():
    with pytest.raises(Exception): EmployeePay(employeeId='e',components=[{'name':'x','kind':'EARNING','amount':'-2'}])
    with pytest.raises(ValueError): calculate(EmployeePay(employeeId='e',components=[{'name':'tax','kind':'TAX','amount':'200'}],standardHours='160',overtimeMultiplier='1.5',dailyRateDivisor='22',currency='INR'))
