from django.urls import path
from rcb.views import *
app_name='fghn'
urlpatterns=[
    path('captain/',captain,name='captain'),
]