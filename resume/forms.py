from django import forms
from .models import Resume, Education, Experience, Project, SkillCategory, Certification, Achievement


# models.Model => python code to Databse structure/ table
# forms.ModelForm => python code to HTML form strucutre   

class ResumeForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = "__all__" # every field from the Resume model in this form.

        # In Django, a Widget is the Python representation of an HTML input element.
        # Widgets are used to customize the appearance and behavior of form fields.

        widgets = {
            "summary": forms.Textarea(attrs={"rows": 4, "placeholder": "Brief professional summary..."}), 
            # <textarea name="summary" rows="4" placeholder="Brief professional summary..."></textarea>
             
            "full_name": forms.TextInput(attrs={"placeholder": "John Doe"}), 
            # <input type="text" name="full_name" placeholder="John Doe">

            "professional_title": forms.TextInput(attrs={"placeholder": "Software Engineer"}),
              # <input type="text" name="professional_title" placeholder="Software Engineer">

            "email": forms.EmailInput(attrs={"placeholder": "john.doe@example.com"}), 
            # <input type="email" name="email" placeholder="john.doe@example.com">

            "phone": forms.TextInput(attrs={"placeholder": "+1 (555) 019-2834"}), 
            # <input type="text" name="phone" placeholder="+1 (555) 019-2834">

            "location": forms.TextInput(attrs={"placeholder": "San Francisco, CA"}),
              # <input type="text" name="location" placeholder="San Francisco, CA">

            "linkedin": forms.URLInput(attrs={"placeholder": "https://linkedin.com/in/username"}), 
            # <input type="url" name="linkedin" placeholder="https://linkedin.com/in/username">

            "github": forms.URLInput(attrs={"placeholder": "https://github.com/username"}), 
            # <input type="url" name="github" placeholder="https://github.com/username">
            
            "portfolio": forms.URLInput(attrs={"placeholder": "https://portfolio.com"}), 
            # <input type="url" name="portfolio" placeholder="https://portfolio.com">
        }


class EducationForm(forms.ModelForm):
    class Meta:
        model = Education
        exclude = ["resume"]
        widgets = {
            "institution": forms.TextInput(attrs={"placeholder": "University of California, Berkeley"}),
            "degree": forms.TextInput(attrs={"placeholder": "Bachelor of Science"}),
            "field_of_study": forms.TextInput(attrs={"placeholder": "Computer Science"}),
            "location": forms.TextInput(attrs={"placeholder": "Berkeley, CA"}),
            "start_date": forms.TextInput(attrs={"placeholder": "Sep 2020"}),
            "end_date": forms.TextInput(attrs={"placeholder": "May 2024 / Present"}),
            "grade": forms.TextInput(attrs={"placeholder": "GPA: 3.8 / 4.0"}),
            "description": forms.Textarea(attrs={"rows": 3, "placeholder": "Relevant coursework, honors, or activities..."}),
        }


class ExperienceForm(forms.ModelForm):
    class Meta:
        model = Experience
        exclude = ["resume"]
        widgets = {
            "company": forms.TextInput(attrs={"placeholder": "Google"}),
            "role": forms.TextInput(attrs={"placeholder": "Software Engineering Intern"}),
            "location": forms.TextInput(attrs={"placeholder": "Mountain View, CA"}),
            "start_date": forms.TextInput(attrs={"placeholder": "Jun 2023"}),
            "end_date": forms.TextInput(attrs={"placeholder": "Sep 2023 / Present"}),
            "description": forms.Textarea(attrs={"rows": 4, "placeholder": "• Designed and implemented microservices...\n• Collaborated with cross-functional teams..."}),
        }


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        exclude = ["resume"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "E-Commerce Platform"}),
            "tech_stack": forms.TextInput(attrs={"placeholder": "Django, React, PostgreSQL"}),
            "github": forms.URLInput(attrs={"placeholder": "https://github.com/username/project"}),
            "live_demo": forms.URLInput(attrs={"placeholder": "https://project-demo.com"}),
            "description": forms.Textarea(attrs={"rows": 3, "placeholder": "Developed a full-stack e-commerce web application with payment integration..."}),
        }


class SkillCategoryForm(forms.ModelForm):
    class Meta:
        model = SkillCategory
        exclude = ["resume"]
        widgets = {
            "category_name": forms.TextInput(attrs={"placeholder": "Programming Languages"}),
            "skills": forms.Textarea(attrs={"rows": 2, "placeholder": "Python, JavaScript, Go, C++ (comma separated)"}),
        }


class CertificationForm(forms.ModelForm):
    class Meta:
        model = Certification
        exclude = ["resume"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "AWS Certified Solutions Architect"}),
            "organization": forms.TextInput(attrs={"placeholder": "Amazon Web Services (AWS)"}),
            "issue_date": forms.TextInput(attrs={"placeholder": "Jan 2024"}),
            "credential_link": forms.URLInput(attrs={"placeholder": "https://credly.com/certs/..."}),
        }


class AchievementForm(forms.ModelForm):
    class Meta:
        model = Achievement
        exclude = ["resume"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "1st Place Hackathon Winner"}),
            "organization": forms.TextInput(attrs={"placeholder": "TechCrunch Disrupt"}),
            "date": forms.TextInput(attrs={"placeholder": "Sep 2023"}),
            "description": forms.Textarea(attrs={"rows": 3, "placeholder": "Developed an AI-powered document search engine in 36 hours..."}),
        }