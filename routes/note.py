from fastapi import APIRouter, Request, Form
from models.note import NoteModel
from schemas.note import NoteSchema
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from config.db import conn
from pymongo import MongoClient
from typing import Optional

note = APIRouter()
templates = Jinja2Templates(directory="templates")   

@note.get("/about", response_class=HTMLResponse)
async def about_page(request: Request):
    return templates.TemplateResponse("about.html", {"request": request})

@note.get("/", response_class=HTMLResponse)
async def read_item(request: Request):
    # Check if user is authenticated
    user_email = request.cookies.get("user_email")
    if not user_email:
        return RedirectResponse(url="/login", status_code=303)
    
    try:
        # Ensure the database and collection exist
        db = conn.get_database("notes")
        collection = db.get_collection("notes")
        
        # Get all documents for the logged-in user
        docs = list(collection.find({"email": user_email}))
        newDocs = []
        for doc in docs:
            newDocs.append({
                "id": str(doc["_id"]),
                "title": doc.get("title", ""),
                "desc": doc.get("desc", ""),
                "important": doc.get("important", False)
            })
        return templates.TemplateResponse("index.html", {"request": request, "notes": newDocs, "user_email": user_email})
    except Exception as e:
        print(f"Error in read_item: {e}")
        return templates.TemplateResponse("index.html", {
            "request": request,
            "notes": [],
            "error": "Could not fetch notes. Please try again later.",
            "user_email": user_email
        })

@note.post("/")
async def create_note(
    request: Request,
    title: str = Form(...),
    desc: str = Form(...),
    important: bool = Form(False)
):
    # Check if user is authenticated
    user_email = request.cookies.get("user_email")
    if not user_email:
        return RedirectResponse(url="/login", status_code=303)
    
    try:
        note_data = {
            "email": user_email,
            "title": title,
            "desc": desc,
            "important": important
        }
        db = conn.get_database("notes")
        collection = db.get_collection("notes")
        collection.insert_one(note_data)
        return RedirectResponse(url="/", status_code=303)
    except Exception as e:
        print(f"Error creating note: {e}")
        return templates.TemplateResponse(
            "index.html",
            {
                "request": request,
                "error": "Could not create note. Please try again.",
                "notes": [],
                "user_email": user_email
            }
        )
    
