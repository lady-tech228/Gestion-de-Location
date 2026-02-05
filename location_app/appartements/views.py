from django.shortcuts import render, get_object_or_404
from .models import Appartement
from .form import LocationForm
from django.shortcuts import redirect

# Create your views here.
def liste_appartements(request):
    appartements = Appartement.objects.all()
    return render(request, 'appartements/liste.html', {'appartements': appartements})

def detail_appartement(request, id):
    appartement = get_object_or_404(Appartement, pk=id)
    return render(request, 'appartements/detail.html', {'appartement': appartement})

def reserver_appartement(request, id):
    appartement = get_object_or_404(Appartement, pk=id)
    if request.method == 'POST':
        form = LocationForm(request.POST)
        if form.is_valid():
            location = form.save(commit=False)
            location.appartement = appartement
            location.save()
            return redirect('liste_appartements')
    else:
        form = LocationForm()
    return render(request, 'appartements/reserver.html', {'appartement': appartement, 'form': form})