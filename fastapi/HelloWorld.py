from fastapi import FastAPI

# Create object 
app = FastAPI()

# Define route / url for request using decorator 
@app.get("/")

# Method / function for this api 
def hello():
    return{'message':'Hello World'} # dictionary 


# Another endpoint
@app.get('/about')
def about():
    return{'message':'CampusX is an education platform where you can learn AI'}

# To run: uvicorn main:app --reload
# --reload : Automatically the server reloads after any change 

# endpoint url/docs ---> Shows auto-generated interactive documentation
