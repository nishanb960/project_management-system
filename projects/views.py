from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from workspaces.models import Workspace, WorkspaceMember
from .models import Project

@login_required
def create_project(request, workspace_slug):
    workspace = get_object_or_404(Workspace, slug=workspace_slug)
    
    # Check permission
    try:
        member = WorkspaceMember.objects.get(user=request.user, workspace=workspace)
        if member.role == 'viewer':
            messages.error(request, "You don't have permission to create projects")
            return redirect('workspaces:workspace_detail', workspace_slug=workspace.slug)
    except WorkspaceMember.DoesNotExist:
        messages.error(request, "You are not a member of this workspace")
        return redirect('workspaces:dashboard')
    
    if request.method == 'POST':
        project = Project.objects.create(
            name=request.POST.get('name'),
            description=request.POST.get('description'),
            priority=request.POST.get('priority', 'medium'),
            workspace=workspace,
            owner=request.user
        )
        messages.success(request, f'Project "{project.name}" created successfully!')
    
    return redirect('workspaces:workspace_detail', workspace_slug=workspace.slug)