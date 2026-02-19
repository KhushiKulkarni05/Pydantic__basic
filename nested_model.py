from pydantic import BaseModel

class Address(BaseModel):

    city: str
    state: str
    pin: str

class Patient(BaseModel):

    name: str
    gender: str
    age: int
    address: Address

address_dict = {'city': 'bengalore', 'state': 'karnataka', 'pin': '560064'}

address1 = Address(**address_dict)

patient_dict = {'name': 'khushi', 'gender': 'female', 'age': 21, 'address': address1}

patient1 = Patient(**patient_dict)

temp = patient1.model_dump_json()

print(type(temp))

