import pytest
from django.contrib.auth.models import User
from rest_framework.test import APIClient

@pytest.fixture
def api_client():
    return APIClient()

@pytest.fixture
def test_password():
    return 'password123'

@pytest.fixture
def professor_user(db, test_password):
    user = User.objects.create_user(username='prof_test', password=test_password)
    user.profile.role = 'PROF'
    user.profile.save()
    return user

@pytest.fixture
def student_user(db, test_password):
    user = User.objects.create_user(username='student_test', password=test_password)
    user.profile.role = 'ETU'
    user.profile.save()
    return user
