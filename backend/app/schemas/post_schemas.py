from pydantic import BaseModel

class Post(BaseModel):
    title:str
    content:str
    journal:str
    published_year:int
