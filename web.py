from html import escape
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from core import get_due, get_subjects, mark_revised, get_syllabus
from fastapi.templating import Jinja2Templates

templates = Jinja2Templates(directory="templates")

app = FastAPI()

@app.get("/")    # runs when you open the page
def home(request: Request):
    return templates.TemplateResponse(request, "home.html", {"due": get_due()})

@app.post("/revised/{topic_id}")
def revised(topic_id:int):
    mark_revised(topic_id)
    return RedirectResponse("/", status_code=303)

@app.get("/syllabus/{subject_id}", response_class=HTMLResponse)
def syllabus(subject_id: int):
    subject = dict(get_subjects()).get(subject_id, "Unknown subject")
    page = f"<a href='/'>Back</a><h1>{escape(subject)}</h1><ul>"
    units = get_syllabus(subject_id)
    for unit in units:
        page += f"<li><h2>Unit {unit}</h2><ol>"
        for name, studied_on in units[unit]:
            page += f"<li style='margin:2px;padding:3px; background-color:#EEEEEE'>{escape(name)}, studied {studied_on or 'not yet'}</li>"
        page += "</ol></li>"
    return page + "</ul>"