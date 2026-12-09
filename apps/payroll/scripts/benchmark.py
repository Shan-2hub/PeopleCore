from time import perf_counter
from app.engine import EmployeePay, calculate

def main():
    employees=[EmployeePay(employeeId=f"synthetic-{i}",components=[{'name':'Base','kind':'EARNING','amount':'4200.00'},{'name':'Allowance','kind':'ALLOWANCE','amount':'400.00'},{'name':'Tax','kind':'TAX','amount':'250.00'}],standardHours='160',overtimeMultiplier='1.5',dailyRateDivisor='22',currency='INR',overtimeHours='4',unpaidLeaveDays='1') for i in range(10000)]
    start=perf_counter()
    results=[calculate(item) for item in employees]
    elapsed=perf_counter()-start
    print({'records':len(results),'seconds':round(elapsed,4),'records_per_second':round(len(results)/elapsed,2)})
if __name__=='__main__': main()
