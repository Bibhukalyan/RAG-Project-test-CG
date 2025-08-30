# Import FastAPI 
from fastapi import FastAPI 
from pydantic import BaseModel 

# Create app instance
app = FastAPI()

class Body(BaseModel):
    text: str

# Define a route using the @app.get decorator
@app.get("/")  
def read_root():
    return {"hello": "world"}

@app.get("/test")  
def read_test_result():
    return "test result"


# Define a route using the @app.post decorator
@app.post("/body")
def read_body(body: Body):
    return {"you sent": body.text}


if __name__ == "__main__":
    import uvicorn
    #uvicorn.run(app, host="localhost", port=8000)
    uvicorn.run(app, host="127.0.0.1", port=8000)