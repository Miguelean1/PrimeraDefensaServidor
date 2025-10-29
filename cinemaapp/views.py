from django.http import HttpResponse
from django.shortcuts import render

from cinemaapp.forms import MovieForm

# este es nuestra unica interacción, registrar pelis con un HTTPRequest lo podemos manejar
def form(request):
    if request.method == 'POST':
        form = MovieForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse("Movie registered successfully. CRACK!")
    else:
        form = MovieForm()
    return render(request, "cinemaapp/form.html", {"form": form})