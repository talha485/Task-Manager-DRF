from django.urls import path
from task.views import TaskList

urlpatterns = [
    path('task/', TaskList.as_view(), name='task-list'),
]