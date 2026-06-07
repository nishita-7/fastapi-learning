from pydantic import BaseModel

# Step 1 - Create pydantic model with ideal schema 
class Patient(BaseModel): # Always import BaseModel
    # Type validation 
    name: str 
    age: int  

# Create dictionary for raw input data
patient_info = {'name': 'nishita', 'age': '22'}

# Instantiate 
patient1 = Patient(**patient_info)

def insert_patient_data(patient: Patient): # Argument receives a Pydantic object
    
    print(patient.name)
    print(patient.age)
    print("Inserted")

def update_patient_data(patient: Patient): 
    print(patient.name)
    print(patient.age)
    print("Updated")
    
insert_patient_data(patient1)

# update_patient_data(patient1)