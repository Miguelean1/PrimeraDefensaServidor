
from . import views
from django.urls import path

    #la url aquí hay que tener cuidado
urlpatterns = [
    path("form", views.form, name="form")
]