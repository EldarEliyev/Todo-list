from rest_framework.routers import DefaultRouter
from django.urls import path, include
from.views import TaskViewSet, task_list, create_task, update_task, delete_task

router = DefaultRouter()

router.register(r'tasks', TaskViewSet)

urlpatterns = [
    path('tasks/',  task_list,  name='task_list'),
    path('create_task/',  create_task,  name='create_task'),
    path('update_task/<int:pk>/',  update_task,  name='update_task'),
    path('delete_task/<int:pk>/',  delete_task,  name='delete_task'),

    path('api/', include(router.urls)),
]