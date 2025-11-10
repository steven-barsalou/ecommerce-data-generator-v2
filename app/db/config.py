from pydantic_settings import BaseSettings

#a class create from the pydantic library that will create your environment variables and validate their types in, case insensitive when it comes to variable and environment variable names
class Settings(BaseSettings):
    
    database_hostname: str
    database_port: str
    database_name: str
    database_username: str
    database_password: str

    class Config: #this will pull in the .env file settings
        env_file = "../.env"

#the data from the .env file will be read into the settings variable
#get the settings by instantiation the Settings class
settings = Settings() # type: ignore 