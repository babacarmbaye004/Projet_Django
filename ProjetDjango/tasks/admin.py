from django.contrib import admin
from .models import Task
from .stat_models import Statistique, Prime

admin.site.register(Task)
admin.site.register(Statistique)
admin.site.register(Prime)