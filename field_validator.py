from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):

    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @field_validator('email')
    @classmethod
    def email_validator(cls, value):

        valid_domains = ['hdfc.com', 'icici.com']
        # abc@gmail.com
        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError('Not a valid domain')

        return value
    
    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()
    
    @field_validator('age', mode='after')
    @classmethod
    def validate_age(cls, value):
        if 0 < value < 100:
            return value
        else:
            raise ValueError('Age should be in between 0 and 100')

    @field_validator('contact_details')
    @classmethod
    def validate_phone(cls,value):

        phone = value.get('phone')
        if phone is None:
            raise ValueError('phone number is required')
        if not phone.isdigit():
            raise ValueError('Phone number must be digit')
        if len(phone)!= 10:
            raise ValueError('phone number should be of 10 digits')
        return value

def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print(patient.contact_details)
    print('updated')

patient_info = {'name':'khushi', 'email':'abc@hdfc.com', 'age': '31', 'weight': 43.2, 'married': False, 'allergies': ['pollen', 'dust'], 'contact_details':{'phone':'9591200252'}}

patient1 = Patient(**patient_info) # validation -> type coercion

update_patient_data(patient1)