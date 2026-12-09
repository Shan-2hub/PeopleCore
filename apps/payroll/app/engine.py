from decimal import Decimal, ROUND_HALF_UP, InvalidOperation
from pydantic import BaseModel, Field, ConfigDict
from typing import Literal
CENT = Decimal('0.01')
def money(value: Decimal) -> Decimal:
    return value.quantize(CENT, rounding=ROUND_HALF_UP)
class Component(BaseModel):
    model_config=ConfigDict(extra='forbid')
    name:str=Field(min_length=1,max_length=100)
    kind:Literal['EARNING','ALLOWANCE','OVERTIME','DEDUCTION','TAX']
    amount:Decimal=Field(ge=0)
    taxable:bool=True
class EmployeePay(BaseModel):
    model_config=ConfigDict(extra='forbid')
    employeeId:str=Field(min_length=1)
    components:list[Component]
    standardHours:Decimal=Field(gt=0,le=Decimal('400'))
    overtimeHours:Decimal=Field(default=Decimal('0'),ge=0,le=Decimal('300'))
    overtimeMultiplier:Decimal=Field(ge=1,le=3)
    unpaidLeaveDays:Decimal=Field(default=Decimal('0'),ge=0,le=31)
    dailyRateDivisor:Decimal=Field(gt=0,le=31)
    currency:str=Field(pattern=r'^[A-Z]{3}$')
class PayResult(BaseModel):
    employeeId:str; gross:Decimal; deductions:Decimal; net:Decimal; breakdown:dict

def calculate(item:EmployeePay)->PayResult:
    earnings=sum((c.amount for c in item.components if c.kind in ('EARNING','ALLOWANCE','OVERTIME')),Decimal('0'))
    explicit_deductions=sum((c.amount for c in item.components if c.kind in ('DEDUCTION','TAX')),Decimal('0'))
    hourly=earnings/item.standardHours
    overtime=hourly*item.overtimeHours*item.overtimeMultiplier
    daily=earnings/item.dailyRateDivisor
    unpaid=daily*item.unpaidLeaveDays
    gross=money(earnings+overtime)
    deductions=money(explicit_deductions+unpaid)
    net=money(gross-deductions)
    if net<0: raise ValueError('Deductions cannot exceed gross pay')
    breakdown={'baseEarnings':str(money(earnings)),'overtime':str(money(overtime)),'unpaidLeaveDeduction':str(money(unpaid)),'configuredDeductions':str(money(explicit_deductions)),'rounding':'ROUND_HALF_UP to 0.01','currency':item.currency}
    return PayResult(employeeId=item.employeeId,gross=gross,deductions=deductions,net=net,breakdown=breakdown)
