from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from decimal import Decimal
from .engine import EmployeePay, calculate
app=FastAPI(title='PeopleCore Payroll Engine',version='1.0.0',description='Deterministic Decimal payroll calculations; no payment execution.')
class Batch(BaseModel): employees:list[EmployeePay]=Field(max_length=500)
@app.get('/health')
def health(): return {'status':'ok','service':'payroll-engine'}
@app.get('/ready')
def ready(): return {'ready':True}
@app.post('/calculate')
def calculate_one(item:EmployeePay):
    try: return calculate(item)
    except ValueError as exc: raise HTTPException(422,str(exc))
@app.post('/calculate/batch')
def calculate_batch(batch:Batch):
    try:
        results=[calculate(x) for x in batch.employees]
        return {'results':[x.model_dump(mode='json') for x in results],'totals':{'gross':str(sum((x.gross for x in results),Decimal('0'))),'net':str(sum((x.net for x in results),Decimal('0')))},'count':len(results)}
    except ValueError as exc: raise HTTPException(422,str(exc))
