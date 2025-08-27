from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

user_db={
    1:{"name":"Sudhanshu","age":30},
    2:{"name":"amrendra","age":28},
    3:{"name":"mustafa","age":25}

}

class User(BaseModel):
    name:str
    age:int

@app.put("/user_db/put/{user_id}")
def user_update(user_id:int,user:User):
    if user_id in user_db:
        user_db[user_id]=user.dict()
        print(user_db)
        return {"message":"User updated successfully","user":user_db[user_id]}
    else :
        return {"message":"user not found "}

@app.delete("/user_db/delete/{user_id}")
def delete_user(user_id:int):
    if user_id in user_db:
        del user_db[user_id]
        return{"message": "user delete successfully"}
    else:
        return{"message":"user not found"}
