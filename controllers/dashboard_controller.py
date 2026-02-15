from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from controllers.auth_controller import get_current_user
from services.record_service import get_user_records, add_record, update_record, delete_record

router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request, username: str = Depends(get_current_user)):
    records = get_user_records(username)
    return templates.TemplateResponse("dashboard.html", {
        "request": request,
        "username": username,
        "records": records
    })

@router.post("/add")
def add(name: str = Form(...), phone: str = Form(...),
        username: str = Depends(get_current_user)):
    add_record(name, phone, username)
    return RedirectResponse("/dashboard", status_code=303)

@router.post("/update/{id}")
def update(id: str, name: str = Form(...), phone: str = Form(...),
           username: str = Depends(get_current_user)):
    update_record(id, name, phone, username)
    return RedirectResponse("/dashboard", status_code=303)

@router.get("/delete/{id}")
def delete(id: str, username: str = Depends(get_current_user)):
    delete_record(id, username)
    return RedirectResponse("/dashboard", status_code=303)

@router.get("/logout")
def logout():
    response = RedirectResponse("/login", status_code=303)
    response.delete_cookie("access_token")
    return response
