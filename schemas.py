from pydantic import BaseModel

class RegisterRequest(BaseModel):
    username: str
    password: str


class LoginRequest(BaseModel):
    username: str
    password: str


class PromptRequest(BaseModel):
    prompt: str
    model: str = "gemini-2.5-flash"
