from html import escape
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from core import get_due, get_subjects, mark_revised, mark_revised_unit, get_syllabus, mark_studied
from fastapi.templating import Jinja2Templates

templates = Jinja2Templates(directory="templates")

app = FastAPI()

@app.get("/")    # runs when you open the page
def home(request: Request):
    return templates.TemplateResponse(request, "home.html", {"due": get_due(), "subjects": get_subjects()})

@app.post("/revised/{topic_id}")
def revised(topic_id:int):
    mark_revised(topic_id)
    return RedirectResponse("/", status_code=303)

@app.post("/revised-unit/{unit_id}")
def revised_unit(unit_id: str):
    mark_revised_unit(unit_id)
    return RedirectResponse("/", status_code=303)

@app.get("/syllabus/{subject_id}")
def syllabus(request: Request, subject_id: int):
    subject = dict(get_subjects()).get(subject_id, "Unknown subject")
    units = get_syllabus(subject_id)

    return templates.TemplateResponse(
        request,
        "syllabus.html",
        {
            "subject": subject,
            "units":units,
        },
    )

@app.post("/studied/{topic_id}")
def studied(topic_id:int):
    mark_studied(topic_id)
    return RedirectResponse("../", status_code=303)