from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
app =FastAPI()

class Account(BaseModel):
  name:str
  balance:float
accounts = {
  1 : {"name":"Vishnu","balance" : 2000000},
  2 : {"name" : "Rahul", "balance" : 20000}
}
@app.get("/account/{account_id}")
def display(account_id:int):
  if account_id not in accounts:
    raise HTTPException(
       status_code = 404 , detail = "Account doesn't Exist")
    return accounts[account_id]
@app.post("/accounts/{account_id}")
def create_account(account_id,account : Account):
  if account_id in accounts:
    raise HTTPException ( status_code = 402, detail = "User already exists")
    accounts[account_id]= account.model_dump()
    return { "message" : "User created Succesfully"}
@app.put("/account/{account_id})
def update_account(account_id,account : Account):
  if account_if not in accounts:
    raise HTTPException (status_code = 404, detail = "USer not Found")
  accounts[account_id] = account.model_dump()
  return accounts[account_id]
