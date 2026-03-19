import os

from pydantic_settings import BaseSettings
from pydantic import Field

print('cwd:', os.getcwd())
print('os env:', os.getenv('OPENROUTER_API_KEY'))

class S(BaseSettings):
    api: str = Field(..., env='OPENROUTER_API_KEY')

    class Config:
        env_file = '.env'
        env_file_encoding = 'utf-8'

s = S()
print('pydantic:', s.api)
