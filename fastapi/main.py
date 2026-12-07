from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/item")
def read_item(name: str , age: int):
    return {"Hello": name, "Age": age}