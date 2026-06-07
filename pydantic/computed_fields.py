from pydantic import BaseModel, EmailStr, computed_field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    
    name: str
    email: EmailStr 
    age: int 
    weight: float
    height: float 
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]
    
    @computed_field
    @property
    def bmi(self) -> float: # The function name is the same name as the variable to be used in the instatiation
        bmi =  round(self.weight/(self.height**2), 2)
        return bmi
    
 
def insert_patient_data(patient: Patient): 
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('BMI', patient.bmi) # Should be same as function name
    print("Inserted")

# Create dictionary for raw input data
patient_info = {'name': 'nishita', 'email': 'abc@hdfc.com', 'linkedin_url': 'http://lin', 'age': '22', 'weight': 75.2, 'height': 1.72,'married': True, 'allergies': ['pollen', 'dust'], 'contact_details': {'email': 'abc@gmail.com', 'phone': '0987654321'}}
# patient_info = {'name': 'nishita', 'age': '22', 'weight': 75.2, 'contact_details': {'email': 'abc@gmail.com', 'phone': '0987654321'}}

# Instantiate 
patient1 = Patient(**patient_info) # validation --> type coercion

insert_patient_data(patient1)
# update_patient_data(patient1)
