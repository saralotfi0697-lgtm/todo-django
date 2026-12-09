from django.urls import path
from . import views
urlpatterns=[
    path('', views.task),
    path('about/',views.about)
]