from pydantic import BaseModel
from typing import Optional
# basemodel includes typecasting ,Automatic error responses,Data validation etc.,
class User(BaseModel):
    id:int
    name:str
    age:int
    relation:bool
    gender:str