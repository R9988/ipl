from django.urls import path
from mi.views import *

app_name='gshjw'

urlpatterns=[
    path('captain/',captain,name='captain'),
]