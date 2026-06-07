from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
import json 
from pydantic import BaseModel, computed_field, Field 
from typing import Annotated, Literal, Optional

class Patient(BaseModel):
    id: Annotated[str, Field(..., description='ID of the patient', examples=['P001'])]
    name: Annotated[str, Field(..., description='Name of the patient')]
    city: Annotated[str, Field(..., description='City where the patient lives')]
    age: Annotated[int, Field(..., gt=0, lt=120, description='Age of the patient')]
    gender: Annotated[Literal['male', 'female', 'others'], Field(..., description='Gender of the patient')]
    weight: Annotated[float, Field(..., gt=0, description='Weight of the patient in metres')]
    height: Annotated[float, Field(..., gt=0, description='Height of the patient in kgs')]
    
    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2), 2)
        return bmi
    
    @computed_field
    @property
    def verdict(self) -> str: # Uses bmi which is also a computed field - triggers the bmi computed field function
        if self.bmi < 18.5:
            return 'Underweight'
        elif self.bmi < 25:
            return 'Normal'
        elif self.bmi < 30: 
            return 'Overweight'
        else: 
            return 'Obese'

class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(default=None)]
    city: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None, gt=0)]
    gender: Annotated[Optional[Literal['male', 'female']], Field(default=None)]
    weight: Annotated[Optional[float], Field(default=None, gt=0)]
    height: Annotated[Optional[float], Field(default=None, gt=0)]

# Create object 
app = FastAPI()

# Helper function to load data from database
def load_data():
    with open('patients.json', 'r') as f:
        data = json.load(f)
    return data 

# Helper function to save updated data to database
def save_data(data):
    with open('patients.json', 'w') as f:
        json.dump(data, f)
        
# Define route / url for request using decorator 
@app.get("/")

# Method / function for this api 
def hello():
    return{'message':'Patient Management System API'} # dictionary 


# Another endpoint
@app.get('/about')
def about():
    return{'message':'A fully functional API to manage your patient records'}

# To run: uvicorn main:app --reload
# --reload : Automatically the server reloads after any change 

# endpoint url/docs ---> Shows auto-generated interactive documentation

# Returns all the patient data to the client 
@app.get('/view')
def view():
    data = load_data()
    return data 

# Returns a particular patient's data to the client 
@app.get('/patient/{patient_id}')
def view_patient(patient_id: str = Path(..., description='ID of the patient in the DB', examples=['P001'])):  # 3 dots means all parameters required
    # Load all the data 
    data = load_data()
    
    if patient_id in data: 
        return data[patient_id]
    
    # return {'error' : 'patient not found'} 
    raise HTTPException(status_code = 404, detail='status not found')

@app.get('/sort')
def sort_patients(sort_by: str = Query(..., description='Sort on the basis of height, weight or BMI'), order: str = Query('asc', description='Sort in ascending or descending order')): # order is optional
    
    valid_fields = ['height', 'weight', 'bmi']
    
    if sort_by not in valid_fields:
         raise HTTPException(status_code=400, detail=f'Invalid field. Select from {valid_fields}')
    
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail= 'Invalid order. Select between asc and desc')
    
    data = load_data()
    
    sort_order = True if order=='desc' else False 
    
    sorted_data = sorted(data.values(), key = lambda x : x.get(sort_by, 0), reverse = sort_order)
    
    return sorted_data

# URL link example to run: http://127.0.0.1:8000/sort?sort_by=height&order=desc

@app.post('/create')
def create_patient(patient: Patient): # patient is in the request body 
    # Load existing data 
    data = load_data()
    
    # Check if patient already exists 
    if patient.id in data:
        raise HTTPException(status_code=400, detail='Patient already exists')
    
    # Add new patient to the database 
    data[patient.id] = patient.model_dump(exclude=['id'])
    
    # Save into json file 
    save_data(data)
    return JSONResponse(status_code=201, content={'message': 'Patient created successfully'})

@app.put('/edit/{patient_id}')
def update_patient(patient_id: str, patient_update: PatientUpdate):
    
    data = load_data()
    
    if patient_id not in data: 
        raise HTTPException(status_code=404, detail='Patient not found')
    
    existing_patient_info = data[patient_id]
    
    updated_patient_info = patient_update.model_dump(exclude_unset=True)
    
    for key, value in updated_patient_info.items():
        existing_patient_info[key] = value
    
    # convert existing_patient_info -> pydantic object Patient -> updated bmi + verdict -> pydantic object -> dictionary -> save data 
    existing_patient_info['id'] = patient_id 
    patient_pydantic_object = Patient(**existing_patient_info)  # Running just this without prev line --> Error --> Since the field 'id' is not there 
    existing_patient_info = patient_pydantic_object.model_dump(exclude='id')
    
    # Add this dictionary to data 
    data[patient_id] = existing_patient_info
    
    # Save data
    save_data(data) 
    return JSONResponse(status_code=200, content={'message': 'Patient updated'})


@app.delete('/delete/{patient_id}')
def delete_patient(patient_id: str):
    
    # Load the data
    data = load_data()
    
    if patient_id not in data:
        raise HTTPException(status_code=404, detail='Patient doesnt exist')
    
    del data[patient_id]
    
    save_data(data)
    
    JSONResponse(status_code=200, content={'message': 'Patient deleted'})