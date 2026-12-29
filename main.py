from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
app =FastAPI()

class Account(BaseModel):
  name:str
  balance:float


class AccountUpdate(BaseModel):
  balance:float | None=None

class Transaction(BaseModel):
  amount:float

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

@app.post("/account/create/{account_id}")
def create_account(account_id: int ,account : Account):
  if account_id in accounts:
    raise HTTPException ( status_code = 402, detail = "User already exists")
  accounts[account_id]= account.model_dump()
  return { "message" : "User created Succesfully"}

@app.put("/account/update/{account_id}")
def update_account(account_id:int ,account : Account):
  if account_id not in accounts:
    raise HTTPException (status_code = 404, detail = "USer not Found")
  accounts[account_id] = account.model_dump()
  return accounts[account_id]

@app.delete("/account/delete/{account_id}")
def delete_user(account_id:int):
  if account_id not in accounts:
    raise HTTPException(status_code=404,detail="User not Found")
  del accounts[account_id]
  return {"message" : "The user has successfully deleted"}

@app.patch("/account/{account_id}/deposit")
def deposit(account_id:int, transaction:Transaction):
  if account_id not in accounts:
    raise HTTPException(status_code=404,detail="User not Found")
  if transaction.amount<=0:
    raise HTTPException(status_code=422,detail="Amount should be grater than zero")
  accounts[account_id]["balance"]+= transaction.amount
  return accounts[account_id]