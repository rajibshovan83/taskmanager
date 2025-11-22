
from django.urls import path
from .views import signup_view, task_list, task_detail, task_create, task_update, task_delete

urlpatterns = [
    path('signup/', signup_view, name='signup'),
    path('', task_list, name='task-list'),
    path('task/<int:pk>/', task_detail, name='task-detail'),
    path('task/create/', task_create, name='task-create'),
    path('task/<int:pk>/update/', task_update, name='task-update'),
    path('task/<int:pk>/delete/', task_delete, name='task-delete'),
]
