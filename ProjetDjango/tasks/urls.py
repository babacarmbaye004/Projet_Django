from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    TaskViewSet,
    StatistiqueViewSet,
    PrimeViewSet,
    task_create_view,
    task_edit_view
)

router = DefaultRouter()
router.register('tasks',  TaskViewSet,        basename='task')
router.register('stats',  StatistiqueViewSet, basename='stat')
router.register('primes', PrimeViewSet,       basename='prime')

urlpatterns = [
    # Templates
    path('web/<int:project_id>/create/', task_create_view, name='task_create'),
    path('web/<int:task_id>/edit/',      task_edit_view,   name='task_edit'),
    # API
    path('', include(router.urls)),
]