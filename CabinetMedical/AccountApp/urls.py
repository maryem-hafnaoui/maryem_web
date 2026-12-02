from django.urls import path
from .views import home
from .views import *

urlpatterns = [
    path('home/<str:name>/', home, name='homePage'),
    path('specialties/', ListSpecialitiesView.as_view(), name='listSpecialties'),
    path('specialties/add/', AddSpecialtyView.as_view(), name='addSpecialty'),
    path('specialties/<int:id>/', detailSpecialities, name='detailSpecialty'),
    path('medecins/', ListMedecin, name='listMedecin'),
    path('medecins/<int:id>/', DetailMedecin, name='detailMedecin'),
]