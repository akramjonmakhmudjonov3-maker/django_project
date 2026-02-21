from django.urls import path
from .views import home, hello, helloid


urlpatterns = [
    path('home/', home, name = "home"),
    path('hello/<str:name>', hello, name= "hello_str"),
    path('helloid/<int:id>', helloid, name= "hello_id")
]

