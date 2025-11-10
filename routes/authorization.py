from fastapi import APIRouter, Request, Form, Response
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from config.db import conn
from passlib.hash import bcrypt

auth = APIRouter()
templates = Jinja2Templates(directory="templates")      

@auth.get("/signup", response_class=HTMLResponse)
async def signup_form(request: Request):
    success = request.query_params.get("success")
    return templates.TemplateResponse("signup.html", {"request": request, "success": success})

@auth.post("/signup")
async def signup_user(
    request: Request,
    username: str = Form(...),
    email: str = Form(...),
    password: str = Form(...)
):
    db = conn.get_database("notes")
    users = db.get_collection("users")

# Check if email already exists
    if users.find_one({"email": email}):
        return templates.TemplateResponse("signup.html", {
            "request": request,
            "error": "Email already registered!"
        })
    
    # Hash password and insert user (bcrypt has 72-byte limit)
    hashed_password = bcrypt.hash(password.encode('utf-8')[:72])
    users.insert_one({"username": username, "email": email, "password": hashed_password})

    return RedirectResponse(url="/login?success=Account created successfully! Please login.", status_code=303)
    

@auth.get("/login", response_class=HTMLResponse)
async def login_form(request: Request):
    success = request.query_params.get("success")
    return templates.TemplateResponse("login.html", {"request": request, "success": success})

@auth.post("/login")
async def login_user(
    request: Request,
    email: str = Form(...),
    password: str = Form(...)
):
    db = conn.get_database("notes")
    users = db.get_collection("users")

    user = users.find_one({"email": email})
    if not user or not bcrypt.verify(password[:72], user["password"]):
        return templates.TemplateResponse("login.html", {
            "request": request,
            "error": "Invalid email or password!"
        })
    
    response = RedirectResponse(url="/", status_code=303)
    response.set_cookie(key="user_email", value=email)
    return response

@auth.get("/logout")
async def logout_user():
    response = RedirectResponse(url="/login", status_code=303)
    response.delete_cookie(key="user_email")
    return response



