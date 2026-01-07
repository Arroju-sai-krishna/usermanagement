from model import User 
from fastapi import FastAPI
# data
users = [
    User(id = 1,name="mohan",age = 20,relation=True,gender="Male")
]
# instance of fastapi
app = FastAPI()
# routes
@app.get("/")
async def homepage():
    return {"message":"welcome to fastapi"}
# getting all users
@app.get("/users")
async def user_info():
    return users
#creating new user
@app.post("/users")
async def create_user(user:User):
    users.append(user)
    return {"message":f"new user created successfully {user}"}
# display specific user using parameter
@app.get("/users/{id}")
async def specific_user(id:int):
    for user in users:
        if user.id == id:
            return user 
    return {"error":f"There is no user with Id-{id}"}
# update
@app.put("/users/{id}")
async def update_user(id:int,user:User):
    for i in range(len(users)):
        if users[i].id == id:
            users[i] = user
            #delete_user = users.pop(i)
            return {"message":f"user data is updated {user}"}
    return {"error":"failed to update"}