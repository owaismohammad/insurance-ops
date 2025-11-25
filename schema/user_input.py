from pydantic import BaseModel, Field, computed_field, field_validator
from typing import Annotated, List, Literal
from config.city_tier import tier_1_cities, tier_2_cities


class UserInput(BaseModel):
    age: Annotated[int, Field(..., description='Age of the User', gt=0, lt=120)]
    height: Annotated[float, Field(..., gt=0, description='Height of the User in meters')]
    weight: Annotated[float, Field(..., gt=0, description='Weight of the User in Kgs')]
    income_lpa: Annotated[float, Field(..., gt=0, description='Income of the User in LPA')]
    smoker: Annotated[bool, Field(..., description='Is User a smoker')]
    city: Annotated[str, Field(..., description='City of the User')]
    occupation: Annotated[Literal['retired', 'freelancer', 'student', 'government_job',
       'business_owner', 'unemployed', 'private_job'], Field(..., description='Occupation of the User')]
    
    @field_validator('city')
    @classmethod
    def normalize_city(cls, model) ->str:
        return model.strip().title()
    
    @computed_field
    @property
    def bmi(self)->float:
        return round((self.weight)/(self.height**2),2)
    
    @computed_field
    @property
    def city_tier(self)-> int:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        else:
            return 3
        
    @computed_field
    @property
    def age_group(self)->str:
        if self.age<=18:
            age_gr = "young"
        elif self.age<=40:
            age_gr = 'adult'
        elif self.age<=60:
            age_gr = 'middle aged'
        else:
            age_gr = 'senior' 
        return age_gr
        
    @computed_field
    @property
    def lifestyle_risk(self)->str:
        if self.smoker and self.bmi>30:
            return "high"
        elif self.smoker or self.bmi>30:
            return "medium"
        else:
            return "low"