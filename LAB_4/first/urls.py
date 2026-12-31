from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name="home"),
    path('submit',views.form_submit,name="submit"),
]
