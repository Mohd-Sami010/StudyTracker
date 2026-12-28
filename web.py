from html import escape
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, RedirectResponse
from core import get_due, get_subjects, mark_revised, get_syllabus

app = FastAPI()

@app.get("/", response_class=HTMLResponse)    # runs when you open the page
def home():
    page = "<h1>Subjects</h1><ul>"
    for subject_id, subject in get_subjects():
        page += f'<li>({subject_id}) {escape(subject)} <a href="/syllabus/{subject_id}">View Syllabus</a></li>'
    page += "</ul>"
    page += "<h1>Due today</h1><ul>"
    for due_date, name, topic_id in get_due():
        page += f"""<li>{escape(name.capitalize())} since {due_date.date()}
            <form method="post" action="/revised/{topic_id}" style="display:inline">
                <button>Revised</button>
            </form></li>
        """
    return page + "</ul>"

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