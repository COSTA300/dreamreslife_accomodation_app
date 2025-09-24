
from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

# Create your models here.
class ApplicationForm(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=400)
    surname = models.CharField(max_length=400)
    id_number = models.CharField(max_length=13)
    institution = models.CharField(max_length=100)
    nsfas_funded = models.BooleanField()
    self_funded = models.BooleanField()
    date_made = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return (f"id: {self.id}, name: {self.name}, surname: {self.surname}, "
                f"id_number: {self.id_number}, institution: {self.institution}, "
                f"nsfas_funded: {self.nsfas_funded}, self_funded: {self.self_funded}, "
                f"date_made: {self.date_made}")


class Entry(models.Model):
    application_form = models.ForeignKey(ApplicationForm, on_delete=models.CASCADE)
    choice_text_of_accomodation = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'entries'

    def __str__(self):
        return (f"id: {self.id}, application_form_id: {self.application_form.id}, "
                f"choice_text_of_accomodation: {self.choice_text_of_accomodation}, "
                f"date_added: {self.date_added}")
