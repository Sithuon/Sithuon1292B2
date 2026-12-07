from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{age}/{name}")
def read_item(age: int, name: str):
    return {"age": age, "name": name}