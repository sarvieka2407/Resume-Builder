from django.urls import path
from . import views


# path() function is used to define URL patterns in Django. It takes a URL pattern, a view function, and an optional name for the URL pattern. The name can be used to refer to the URL pattern in templates and views. 

"""
When the user visits localhost:8000/create/, Django first checks config/urls.py, then resume/urls.py, 
where it matches the URL to the create_resume() view. 
The view executes its business logic (such as creating a form, validating data, or interacting with the database) 
and then calls render(), which loads the create_resume.html template, injects the required data (context) into it, 
generates the final HTML page, and sends it back to the browser for display.

"""

urlpatterns = [
    path("", views.home, name="home"),
    path("create/", views.create_resume, name="create_resume"),
    path("build/<int:id>/", views.build_resume, name="build_resume"),
    path("save-section/<int:id>/", views.save_section, name="save_section"),
    path("delete/<str:model_name>/<int:entry_id>/", views.delete_entry, name="delete_entry"),
    path("resume/<int:id>/", views.view_resume, name="view_resume"),
]