from pydantic import *
class UserSignup(BaseModel):
    email:EmailStr
    password:str
    @field_validator("email")
    def validate_email(cls,value):
        username=value.split("@")[0]
        if len(username)<2:
            raise ValueError("Email username must be atleast 2 characters.")
        return value
    @field_validator("password")
    def validate_password(cls,value):
        if len(value)<6:
            raise ValueError("Password must be at least 6 characters")
        if len(value)>64:
            raise ValueError("Password too long")
        return value
class UserLogin(BaseModel):
    email:EmailStr
    password:str
class VerifyCode(BaseModel):
    email: EmailStr
    code: str
class UserResponse(BaseModel):
    id:int
    email:EmailStr
    is_verified:bool
    class Config:
        from_attributes=True
class HealthDataInput(BaseModel):
    sleep_hours:float
    step_count:int
    resting_hr:int|None=None
    calories_burned:float|None=None
    stand_time:float|None=None
    mood_score:int|None=None
    work_hours:float|None=None
    @field_validator("sleep_hours")
    def validate_sleep(cls,value):
        if value<0 or value>24:
            raise ValueError("Sleep hours must be between 0 and 24")
        return value
    @field_validator("step_count")
    def validate_steps(cls,value):
        if value<0 or value>100000:
            raise ValueError("Invalid step count")
        return value
    @field_validator("resting_hr")
    def validate_hr(cls,value):
        if value is not None and (value<30 or value>220):
            raise ValueError("Invalid heart rate")
        return value
    @field_validator("mood_score")
    def validate_mood(cls,value):
        if value is not None and (value<1 or value>10):
            raise ValueError("Mood score must be between 1 and 10")
        return value
    @field_validator("work_hours")
    def validate_work(cls,value):
        if value is not None and (value<0 or value>24):
            raise ValueError("Work hours must be between 0 and 24")
        return value
    @field_validator("calories_burned")
    def validate_calories(cls, value):
        if value is not None and (value < 0 or value > 10000):
            raise ValueError("Invalid calories burned")
        return value
    @field_validator("stand_time")
    def validate_stand_time(cls, value):
        if value is not None and (value < 0 or value > 24):
            raise ValueError("Stand time must be between 0 and 24")
        return value