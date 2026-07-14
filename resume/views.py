# what is views.py : This file contains the views for the resume application, handling the logic for displaying, creating, and managing resumes.

# what is views.py in django? : In Django, `views.py` is a module that contains view functions or classes that handle the logic for processing requests and returning responses. 
# Views are responsible for retrieving data from the database, processing it, and rendering templates to generate HTML pages or returning other types of responses (like JSON).
# Each view corresponds to a specific URL pattern defined in the `urls.py` file, allowing users to interact with the application through web requests.

from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_POST # only allow POST reuqests, reject GET requests
from django.forms.models import model_to_dict

from .models import Resume, Education, Experience, Project, SkillCategory, Certification, Achievement
from .forms import (
    ResumeForm,
    EducationForm,
    ExperienceForm,
    ProjectForm,
    SkillCategoryForm,
    CertificationForm,
    AchievementForm,
)

# render() => directly sends the webpage to the user, while redirect() => sends a response to the user's browser (not html), instructing it to make a new request to a different URL. 
# get_object_or_404(): If the object exists, it returns it; if not, it raises a 404 error, indicating that the requested resource was not found.


# it holds all the incoming data from the user's browser session => url, http method, who logged in, cookies etc. 
# Resume.objects.all() => db query written in django orm syntax, 'Resume' is the model name i.e. the specific db table u want to query


def home(request):
    # django orm to talk to the databse: Go to the database, find the Resume table, and grab every single row inside it
    resumes = Resume.objects.all().order_by("-id") # sort in DESC order,  newest resume will be on top
    return render(request, "resume/home.html", {"resumes": resumes}) 

# render(Request, Template, Context) => template: html page, context: data you want the HTML page to have access to.
# render() => combines html page and the data we fetched from the databse 

def create_resume(request):
    if request.method == "POST": # when form is filled and submit button is hit
        form = ResumeForm(request.POST) # filled in text fields from the user (Django creates a form instance, but this time it stuffs the user's submitted data (request.POST) inside it.)
        if form.is_valid():
            resume = form.save()
            return redirect("build_resume", id=resume.id)
    else:
        form = ResumeForm() # empty text fields for the user to fill in
    return render(request, "resume/create_resume.html", {"form": form})


def build_resume(request, id):
    resume = get_object_or_404(Resume, id=id)
    
    context = {
        "resume": resume,
        "education_form": EducationForm(),
        "experience_form": ExperienceForm(),
        "project_form": ProjectForm(),
        "skills_form": SkillCategoryForm(),
        "certification_form": CertificationForm(),
        "achievement_form": AchievementForm(),
        "educations": resume.educations.all(),
        "experiences": resume.experiences.all(),
        "projects": resume.projects.all(),
        "skills": resume.skill_categories.all(),
        "certifications": resume.certifications.all(),
        "achievements": resume.achievements.all(),
    }
    return render(request, "resume/build_resume.html", context)


def view_resume(request, id):
    resume = get_object_or_404(Resume, id=id)

    parsed_skills = []

    for skill_cat in resume.skill_categories.all():
        parsed_skills.append({
            "category_name": skill_cat.category_name,
            "skills_list": [
                skill.strip()
                for skill in skill_cat.skills.split(",")
                if skill.strip()
            ],
        })

    context = {
        "resume": resume,
        "educations": resume.educations.all(),
        "experiences": resume.experiences.all(),
        "projects": resume.projects.all(),
        "skills": parsed_skills,
        "certifications": resume.certifications.all(),
        "achievements": resume.achievements.all(),
    }

    return render(request, "resume/view_resume.html", context)


@require_POST # this function will only accept POST method requests (adding / creating method, modifying database)
def save_section(request, id): #id = 5, i.e. resume 5 and so on 
    resume = get_object_or_404(Resume, id=id)
    section = request.POST.get("section") # will return "education"

    # request.POST : (data inputted by the user in form fields i.e. frontend data) 
    # a dictionary-like object that contains all the data submitted in the POST request. 
    """

    {
    "section": "education",
    "institution": "BITS",
    "degree": "B.E."
    }

    """
    # It allows you to access the values of form fields by their names. In this case, we are retrieving the value of the "section" field from the submitted form data.

# dispatch table / lookup table / mapping table: a dictionary that maps keys to values, allowing for efficient retrieval of values based on their corresponding keys.

    form_map = {
        "education": (EducationForm, Education),
        "experience": (ExperienceForm, Experience),
        "project": (ProjectForm, Project),
        "skills": (SkillCategoryForm, SkillCategory),
        "certification": (CertificationForm, Certification),
        "achievement": (AchievementForm, Achievement),
    }
    
    if section not in form_map:
        return JsonResponse({"success": False, "error": "Invalid section"}, status=400)
        
    form_class, model_class = form_map[section]
    form = form_class(request.POST)
    
    if form.is_valid():
        instance = form.save(commit=False)
        instance.resume = resume
        instance.save()
        return JsonResponse({
            "success": True,
            "entry": model_to_dict(instance),
        })
    else:
        return JsonResponse({"success": False, "errors": form.errors.get_json_data()}, status=400)


@require_POST
def delete_entry(request, model_name, entry_id):
    model_map = {
        "education": Education,
        "experience": Experience,
        "project": Project,
        "skills": SkillCategory,
        "certification": Certification,
        "achievement": Achievement,
    }
    
    if model_name not in model_map:
        return JsonResponse({"success": False, "error": "Invalid model name"}, status=400)
        
    model_class = model_map[model_name]
    entry = get_object_or_404(model_class, id=entry_id)
    entry.delete()
    return JsonResponse({"success": True})






