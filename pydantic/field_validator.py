from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator, model_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    
    name: str
    email: EmailStr 
    age: int 
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]
    
    # Validate whether the patient is an employee of hdfc or icici 
    @field_validator('email') # decorator
    @classmethod # Mention it is a class method
    def email_validator(cls, value):
        valid_domains = ['hdfc.com', 'icici.com']
        domain_name = value.split('@')[-1]
        
        if domain_name not in valid_domains:
            raise ValueError('Not a valid domain')
        
        return value
    
    @field_validator('name', mode = 'after') # default mode is after i.e., it happens after type coercion; before --> happens before type coercion
    @classmethod
    def transform_name(cls, value):
        return value.upper()
    
    @field_validator('age')#, mode='before') # if age is passed as string, it raises error as it cannot compare int & string
    @classmethod
    def validate_age(cls, value):
        if 0 < value < 100: 
            return value 
        else: 
            raise ValueError('Age should be in between 0 and 100')
    
    @model_validator(mode='after')
    def validate_emergency_contact(self):
        if self.age > 60 and 'emergency' not in self.contact_details:
            raise ValueError('Patients older than 60 must have emergency contact')
        else: 
            return self
    
 
def insert_patient_data(patient: Patient): 
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print("Inserted")

def update_patient_data(patient: Patient): 
    print(patient.name)
    print(patient.age)
    print("Updated")
    
# Create dictionary for raw input data
patient_info = {'name': 'nishita', 'email': 'abc@hdfc.com', 'linkedin_url': 'http://lin', 'age': '22', 'weight': 75.2, 'married': True, 'allergies': ['pollen', 'dust'], 'contact_details': {'email': 'abc@gmail.com', 'phone': '0987654321'}}
# patient_info = {'name': 'nishita', 'age': '22', 'weight': 75.2, 'contact_details': {'email': 'abc@gmail.com', 'phone': '0987654321'}}

# Instantiate 
patient1 = Patient(**patient_info) # validation --> type coercion

insert_patient_data(patient1)
# update_patient_data(patient1)
