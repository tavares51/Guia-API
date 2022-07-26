from django.conf.urls import url
from django.urls import path
from contact import views 
from rest_framework.urlpatterns import format_suffix_patterns

urlpatterns = [ 
    #path('contact/', views.ContactView.as_view()),
]

urlpatterns = format_suffix_patterns(urlpatterns)