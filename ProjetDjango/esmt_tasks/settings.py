from pathlib import Path
from decouple import config
from datetime import timedelta

BASE_DIR = Path(__file__).resolve().parent.parent

# Secrets lus depuis .env
SECRET_KEY = config('SECRET_KEY')
DEBUG = config('DEBUG', cast=bool)

ALLOWED_HOSTS = ['*']

# Applications installées
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # Librairies
    'rest_framework',
    'corsheaders',
    'django_filters',
    'drf_spectacular',
    # Nos apps
    'accounts',
    'projects',
    'tasks',
    'notifications',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'corsheaders.middleware.CorsMiddleware',  # CORS en haut !
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'esmt_tasks.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'esmt_tasks.wsgi.application'

# SQLite — simple et sans configuration
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'fr-fr'
TIME_ZONE = 'Africa/Dakar'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# DRF
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticated',
    ),
    'DEFAULT_FILTER_BACKENDS': (
        'django_filters.rest_framework.DjangoFilterBackend',
    ),
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',
}

# CORS — autoriser Angular
CORS_ALLOWED_ORIGINS = [
    'http://localhost:4200',
    'http://127.0.0.1:4200',
]

SIMPLE_JWT = {
    # Le token d'accès expire après 60 minutes
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=60),
    # Le refresh token expire après 24 heures
    'REFRESH_TOKEN_LIFETIME': timedelta(days=1),
    # Générer un nouveau refresh token à chaque refresh
    'ROTATE_REFRESH_TOKENS': True,
    # Type du token dans le header
    'AUTH_HEADER_TYPES': ('Bearer',),
}

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
LOGIN_URL = '/api/auth/web/login/'

# ===== SWAGGER / OpenAPI =====
SPECTACULAR_SETTINGS = {
    'TITLE'          : 'ESMT Tasks API',
    'DESCRIPTION'    : '''
        API de gestion des tâches collaboratives pour l'ESMT.
        Deux profils : Étudiant et Professeur.
        Authentification via JWT (Bearer Token).
    ''',
    'VERSION'        : '1.0.0',
    'SERVE_INCLUDE_SCHEMA': False,
    # Grouper les endpoints par app
    'TAGS': [
        {'name': 'auth',          'description': 'Authentification & Profils'},
        {'name': 'projects',      'description': 'Gestion des projets'},
        {'name': 'tasks',         'description': 'Gestion des tâches'},
        {'name': 'stats',         'description': 'Statistiques'},
        {'name': 'primes',        'description': 'Calcul des primes'},
        {'name': 'notifications', 'description': 'Notifications'},
    ],
    # Configurer l'auth JWT dans Swagger
    'COMPONENT_SPLIT_REQUEST': True,
    'SWAGGER_UI_SETTINGS': {
        'persistAuthorization': True,  # Garder le token entre les requêtes
    },
}