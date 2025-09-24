
from django.shortcuts import render, redirect
from .models import ApplicationForm, Entry
from django.contrib.auth.decorators import login_required

@login_required
def chat(request):
    return render(request, 'dreamres_life/chat.html')

def index(request):
    return render(request, 'dreamres_life/index.html')

@login_required
def applications(request):
    all_applications = ApplicationForm.objects.filter(user=request.user).order_by('-date_made')
    context = {'applications': all_applications}
    return render(request, 'dreamres_life/applications.html', context)

@login_required
def apply(request):
    if request.method == 'POST':
        nsfas_funded = request.POST.get('nsfas_funded') == 'yes'
        self_funded = request.POST.get('self_funded') == 'yes'

        application_form = ApplicationForm.objects.create(
            user=request.user,
            name=request.POST.get('name'),
            surname=request.POST.get('surname'),
            id_number=request.POST.get('id_number'),
            institution=request.POST.get('institution'),
            nsfas_funded=nsfas_funded,
            self_funded=self_funded
        )

        Entry.objects.create(
            application_form=application_form,
            choice_text_of_accomodation=request.POST.get('desired_accommodation')
        )

        return redirect('dreamres_life:applications')

    return render(request, 'dreamres_life/apply.html')

def browse_accomodations(request):
    return render(request, 'dreamres_life/browse_accomodation_page.html')

def property_details_view(request):
    return render(request, 'dreamres_life/property_details_page.html')
