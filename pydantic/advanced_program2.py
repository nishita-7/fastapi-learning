from pydantic import BaseModel, EmailStr, AnyUrl, Field 
from typing import List, Dict, Optional, Annotated

# Step 1 - Create pydantic model with ideal schema 
class Patient(BaseModel):
    # Type validation 
    # Default - All fields required 
    # name: str = Field(max_length=50) # Only 50 characters in name allowed
    name: Annotated[str, Field(max_length=50, title='Name of the patient', description='Give the name of the patient in less than 50 characters', examples=['nishita', 'amit'])] # Can add both field & data validation and metadata 
    email: EmailStr  # Data Validation - raises ValidationError 
    linkedin_url: AnyUrl
    
    # Custom validation  
    age: int = Field(gt=0, lt=120)
    # weight: float = Field(gt=0)
    weight: Annotated[float, Field(gt=0, strict=True)] # Dont allow type conversion 
    
    # married: bool = False # Default value 
    married: Annotated[bool, Field(default=None, description='Is the patient married or not')]
    
    # To make the field optional; Give a default value 
    allergies: Annotated[Optional[List[str]], Field(deault=None, max_length=5)] # Why not use typing -- To ensure the items in the list are also validated not just whether it is a list or not 
    # allergies: Optional[List[str]] = Field(max_length=5)
    contact_details: Dict[str, str]
    

def insert_patient_data(patient: Patient): # Argument receives a Pydantic object
    
    print(patient.name)
    print(patient.age)
    print(patient.allergies) # If not mentioned - Returns 'None'
    print(patient.married)
    print("Inserted")

def update_patient_data(patient: Patient): 
    print(patient.name)
    print(patient.age)
    print("Updated")
    
# Create dictionary for raw input data
patient_info = {'name': 'nishita', 'email': 'abc@gmail.com', 'linkedin_url': 'http://lin', 'age': '22', 'weight': 75.2, 'married': True, 'allergies': ['pollen', 'dust'], 'contact_details': {'email': 'abc@gmail.com', 'phone': '0987654321'}}
# patient_info = {'name': 'nishita', 'age': '22', 'weight': 75.2, 'contact_details': {'email': 'abc@gmail.com', 'phone': '0987654321'}}

# Instantiate 
patient1 = Patient(**patient_info)

insert_patient_data(patient1)
# update_patient_data(patient1)
