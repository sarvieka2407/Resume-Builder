from django.contrib import admin
from django.urls import path, include

urlpatterns = [

    # If the URL starts with admin/ → send it to Django Admin.
    # Everything else ("") → send it to the Resume app.

    path("admin/", admin.site.urls),
    path("", include("resume.urls")),

    # include() => http://127.0.0.1:8000/create/ after matching, "http://127.0.0.1:8000" Django passes the remaining path ("create/") over to resume/urls.py.

    # resume.urls -> resume/urls.py
]