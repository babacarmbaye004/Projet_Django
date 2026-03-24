from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from .views import (
    RegisterView, UserMeView,
    login_view, register_view,
    logout_view, profile_view
)

urlpatterns = [

    # ── API DRF ──────────────────────────────
    path('register/', RegisterView.as_view(),         name='api-register'),
    path('login/',    TokenObtainPairView.as_view(),  name='token-login'),
    path('refresh/',  TokenRefreshView.as_view(),     name='token-refresh'),
    path('me/',       UserMeView.as_view(),           name='me'),

    # ── TEMPLATES ────────────────────────────
    path('web/login/',    login_view,    name='login'),
    path('web/register/', register_view, name='register'),
    path('web/logout/',   logout_view,   name='logout'),
    path('web/profile/',  profile_view,  name='profile'),
]