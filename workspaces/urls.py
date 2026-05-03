from django.urls import path
from . import views

app_name = 'workspaces'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('workspace/create/', views.create_workspace, name='create_workspace'),
    path('workspace/<slug:workspace_slug>/', views.workspace_detail, name='workspace_detail'),
    path('workspace/<slug:workspace_slug>/invite/', views.invite_member, name='invite_member'),
]