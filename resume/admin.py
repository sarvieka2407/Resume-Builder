from django.contrib import admin
from .models import Resume, Education, Experience, Project, SkillCategory, Certification, Achievement

"""
Django Admin is an automatically generated administrative interface built on top of the Django ORM. 
After registering models in admin.py, it provides authenticated administrators with a secure dashboard 
to perform CRUD operations on the application's database without writing custom views or SQL queries.
"""

class EducationInline(admin.TabularInline):
    model = Education
    extra = 1


class ExperienceInline(admin.TabularInline):
    model = Experience
    extra = 1


class ProjectInline(admin.TabularInline):
    model = Project
    extra = 1


class SkillCategoryInline(admin.TabularInline):
    model = SkillCategory
    extra = 1


class CertificationInline(admin.TabularInline):
    model = Certification
    extra = 1


class AchievementInline(admin.TabularInline):
    model = Achievement
    extra = 1


@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ("full_name", "professional_title", "email")
    inlines = [
        EducationInline,
        ExperienceInline,
        ProjectInline,
        SkillCategoryInline,
        CertificationInline,
        AchievementInline,
    ]


admin.site.register(Education)
admin.site.register(Experience)
admin.site.register(Project)
admin.site.register(SkillCategory)
admin.site.register(Certification)
admin.site.register(Achievement)