from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models import User, PromptHistory
from schemas import RegisterRequest, LoginRequest, PromptRequest
from auth import hash_password, verify_password, create_access_token, get_current_user
from gemini import generate_response

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Simple Gemini FastAPI")

# REGISTER 
@app.post("/register")
def register(data: RegisterRequest, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.username == data.username).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    user = User(
        username=data.username,
        password=hash_password(data.password)
    )

    db.add(user)
    db.commit()
    return {"message": "User registered successfully"}



# LOGIN
@app.post("/login")
def login(data: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == data.username).first()
    if not user or not verify_password(data.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"user_id": user.id})
    return {"access_token": token, "token_type": "bearer"}


# PROMPT 
@app.post("/prompt")
def prompt_ai(
    data: PromptRequest,
    db: Session = Depends(get_db)
):
    response = generate_response(data.prompt, data.model)

    history = PromptHistory(
        prompt=data.prompt,
        response=response,
        model=data.model
    )
    db.add(history)
    db.commit()

    return {"response": response}


#HEALTH 
@app.get("/health")
def health():
    return {"status": "ok"}
