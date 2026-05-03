from django.urls import path
from . import views

app_name = 'projects'  # This is important!

urlpatterns = [
    path('workspace/<slug:workspace_slug>/create/', views.create_project, name='create_project'),
]