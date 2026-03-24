from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ProjectViewSet,
    dashboard_view,
    project_create_view,
    project_detail_view
)

router = DefaultRouter()
router.register('', ProjectViewSet, basename='project')

urlpatterns = [

    # ── TEMPLATES ────────────────────────────
    path('web/dashboard/', dashboard_view,       name='dashboard'),
    path('web/create/',    project_create_view,  name='project_create'),
    path('web/<int:pk>/',  project_detail_view,  name='project_detail'),

    # ── API ──────────────────────────────────
    path('', include(router.urls)),
]