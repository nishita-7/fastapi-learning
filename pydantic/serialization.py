from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    pincode: str 

class Patient(BaseModel):
    name: str
    gender: str # = 'Male'
    age: int 
    address: Address # Uses the model Address as a field here 

address_dict = {'city': 'Gurgaon', 'state': 'Haryana', 'pincode': '122001'}
address1 = Address(**address_dict)

patient_dict = {'name': 'nishita', 'gender': 'female', 'age': 22, 'address': address1}
patient1 = Patient(**patient_dict)

temp = patient1.model_dump() # Converts to Python dictionary
print(temp)
print(type(temp))

temp1 = patient1.model_dump(include=['name', 'gender'])  # Export only particular fields 
print(temp1)
print(type(temp1))

temp2 = patient1.model_dump(exclude=['name', 'gender']) # Exports everything except name & gender
print(temp2)

temp3 = patient1.model_dump(exclude={'address': ['state']})
print(temp3)

# patient1.model_dump_json() ---> Converts to JSON format 
# exclude_unset --> The fields not set is not exported i.e., if gender is not set then gender wont be seen irrespective of the default