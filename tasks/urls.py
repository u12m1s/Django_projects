from django.urls import path, include
from . import views
from rest_framework import routers

router = routers.DefaultRouter()
router.register(r'api/tasks', views.TaskViewSet, basename='task-api')
urlpatterns = [
    path('', views.task_list, name='task_list'),
    path('<int:pk>/', views.task_detail, name='task_detail'),
    path('task/new/', views.task_create, name='task_create'),
    path('task/<int:pk>/edit', views.task_update, name='task_update'),
    path('task/<int:pk>/delete', views.task_delete, name='task_delete'),
    path('task/<int:pk>/toggle', views.toggle_task_status, name='toggle_task_status'),
    path('', include(router.urls)),
]