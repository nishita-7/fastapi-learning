def insert_patient_data(name: str, age: int):
    print(name)
    print(age)
    print("Inserted into database")

insert_patient_data('nitish', 'thirty') # No type validation & type hinting is not strong enough


def insert_patient_data(name: str, age: int):
    if type(name) == str and type(age) == int:
        if age < 0: 
            raise ValueError('Age cannot be negative') # Data validation for a single field
        else: 
            print(name)
            print(age)
            print("Inserted into database")
    else: 
        raise TypeError("Incorrect data type")
# Right method but not scalable 


def update_patient_data(name: str, age: int):
    if type(name) == str and type(age) == int:
        print(name)
        print(age)
        print("Updated")
    else: 
        raise TypeError("Incorrect data type")
# Redundant & manual code for multiple functions, even though same usage 

# Suppose we need to make sure age is not negative - We need DATA VALIDATION for this. 
# Without Pydantic - Requires extra if-else statement for every field and every function 
# Too much boilerplate - Not suitable for production systemss
