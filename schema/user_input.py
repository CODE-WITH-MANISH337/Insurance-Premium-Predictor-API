from pydantic import BaseModel, Field, computed_field, field_validator
from typing import Literal, Annotated
from config.city_tier import tier_1_cities,tier_2_cities








class UserInput(BaseModel):
    age: Annotated[int, Field(..., gt=0, lt=120, description='Age of the user')]
    weight: Annotated[float, Field(..., gt=0, lt=120, description='weight of the user in kgs')]
    height: Annotated[float, Field(..., gt=0, lt=2.5, description='height of the user in meters')]
    income_lpa: Annotated[int, Field(..., gt=0, description='Salary of the user in lpa')]
    smoker: Annotated[bool, Field(..., description='Is the user a smoker')]
    city: Annotated[str, Field(..., description='The city user belongs')]
    occupation: Annotated[Literal['retired', 'freelancer', 'student', 'government_job',
       'business_owner', 'unemployed', 'private_job'], Field(..., description='occupation of user')]

    @field_validator('city')
    def normalize_city(cls, v: str)->str    :
        v = v.strip().title()
        return v
    
    
    @computed_field
    def bmi(self) -> float:
        return round(self.weight / (self.height ** 2), 2)

    @computed_field
    def lifestyle_risk(self) -> str:
        if self.smoker and self.bmi > 30:
            return 'high'
        elif self.smoker or self.bmi > 27:
            return 'medium'
        else:
            return 'low'

    @computed_field
    def age_group(self) -> str:
        if self.age < 25:
            return 'young'
        elif self.age < 45:
            return "adult"
        elif self.age < 60:
            return 'middle_age'
        return 'senior'

    @computed_field
    def city_tier(self) -> int:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        else:
            return 3