from django.db import models
# Go inside the django.db package, find the models module, and bring it into this file so I can use it to build my database tables.

"""
The models module provides the structural building blocks (like CharField, IntegerField, EmailField), and when you combine them to write a class, you are handing a blueprint over to the Django ORM engine. 
The ORM then handles the heavy lifting of talking to the database for you.
"""

# this is not just a python class, it represents a database table. The ORM will create a table in the database with the name of the class (Resume) and the fields defined in the class as columns in that table.
# models.Model : basic Python structure into an active blueprint for a database table.

class Resume(models.Model):
    full_name = models.CharField(max_length=100)
    professional_title = models.CharField(max_length=100, blank=True)

    email = models.EmailField()
    phone = models.CharField(max_length=20)

    location = models.CharField(max_length=200)

    linkedin = models.URLField(blank=True)
    github = models.URLField(blank=True)
    portfolio = models.URLField(blank=True)

    summary = models.TextField(blank=True)

    def __str__(self):
        return self.full_name



# Creating seperate tables and linking them to the Resume table using ForeignKey. This allows for a one-to-many relationship, where one resume can have multiple educations, experiences, projects, skills, certifications, and achievements.

class Education(models.Model):

    resume = models.ForeignKey(
        Resume,

        # Cascade Delete=> if parent (Resume) is deleted, all related child (Education) will also be deleted.
        on_delete=models.CASCADE,

        related_name="educations" # instead of using the default related name (education_set), we can use "educations" to access all education entries related to a specific resume.
    )

    institution = models.CharField(max_length=200)

    degree = models.CharField(max_length=200)

    field_of_study = models.CharField(max_length=200)

    location = models.CharField(max_length=100, blank=True)

    start_date = models.CharField(max_length=30)

    end_date = models.CharField(max_length=30)

    grade = models.CharField(max_length=30, blank=True)

    description = models.TextField(blank=True)

    def __str__(self):
        return self.institution


class Experience(models.Model):

    resume = models.ForeignKey(
        Resume,
        on_delete=models.CASCADE,
        related_name="experiences"
    )

    company = models.CharField(max_length=200)

    role = models.CharField(max_length=200)

    location = models.CharField(max_length=100, blank=True)

    start_date = models.CharField(max_length=30)

    end_date = models.CharField(max_length=30)

    description = models.TextField()

    def __str__(self):
        return self.company


class Project(models.Model):

    resume = models.ForeignKey(
        Resume,
        on_delete=models.CASCADE,
        related_name="projects"
    )

    title = models.CharField(max_length=200)

    tech_stack = models.CharField(max_length=300)

    github = models.URLField(blank=True)

    live_demo = models.URLField(blank=True)

    description = models.TextField()

    def __str__(self):
        return self.title


class SkillCategory(models.Model):

    resume = models.ForeignKey(
        Resume,
        on_delete=models.CASCADE,
        related_name="skill_categories"
    )

    category_name = models.CharField(max_length=100)

    skills = models.TextField(
        help_text="Separate skills using commas."
    )

    def __str__(self):
        return self.category_name


class Certification(models.Model):

    resume = models.ForeignKey(
        Resume,
        on_delete=models.CASCADE,
        related_name="certifications"
    )

    name = models.CharField(max_length=200)

    organization = models.CharField(max_length=200)

    issue_date = models.CharField(max_length=30)

    credential_link = models.URLField(blank=True)

    def __str__(self):
        return self.name


class Achievement(models.Model):

    resume = models.ForeignKey(
        Resume,
        on_delete=models.CASCADE,
        related_name="achievements"
    )

    title = models.CharField(max_length=200)

    organization = models.CharField(max_length=200)

    date = models.CharField(max_length=30)

    description = models.TextField(blank=True)

    def __str__(self):
        return self.title
    
class Leaderships(models.Model):

    resume = models.ForeignKey(
        Resume, 
        on_delete=models.CASCADE,
        related_name="leaderships"  
    )

    title = models.CharField(max_length=200)

    organization = models.CharField(max_length=200)

    date = models.CharField(max_length=30)

    description = models.TextField(blank=True)

    def __str__(self):
        return self.title
