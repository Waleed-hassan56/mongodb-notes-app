from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from routes.note import note
from routes.authorization import auth

app = FastAPI()
# app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(note)
app.include_router(auth)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8005)