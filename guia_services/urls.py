from django.conf.urls import url 
from guia_services import views

urlpatterns = [ 
    url(r'^api/weather$', views.weather),
]