from django.urls import path
from srh.views import *
app_name='ghj'
urlpatterns=[
    path('captain/',captain,name='captain'),
]