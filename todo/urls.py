from django.contrib import admin
from django.urls import path , include
from .views import home , add_task , update_task , delete_task , toggle_task,about
urlpatterns = [
    path("" , home , name="home"),
    path("about/" , about, name="about"),
    path("add/" , add_task , name="add_task"),
    path("update/<int:task_id>/" , update_task , name="update_task"),
    path("delete/<int:task_id>/" , delete_task , name="delete_task" ),
    path('toggle/<int:task_id>/', toggle_task, name='toggle_task'),

    
]
