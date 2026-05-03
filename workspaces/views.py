from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Q
from .models import Workspace, WorkspaceMember
from projects.models import Project
from tasks.models import Task
from django.contrib.auth.models import User
from django.contrib.auth import get_user_model

User = get_user_model()

@login_required
def dashboard(request):
    """Main dashboard showing user's workspaces and overview"""
    user_workspaces = request.user.workspaces.all()
    
    # Get recent tasks
    recent_tasks = Task.objects.filter(
        Q(assignee=request.user) | Q(project__members=request.user)
    ).order_by('-created_at')[:10]
    
    # Statistics
    total_projects = Project.objects.filter(workspace__members=request.user).count()
    total_tasks = Task.objects.filter(
        Q(assignee=request.user) | Q(project__members=request.user)
    ).count()
    completed_tasks = Task.objects.filter(
        Q(assignee=request.user) | Q(project__members=request.user),
        status='completed'
    ).count()
    
    context = {
        'workspaces': user_workspaces,
        'recent_tasks': recent_tasks,
        'total_projects': total_projects,
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
    }
    return render(request, 'workspaces/dashboard.html', context)

@login_required
def workspace_detail(request, workspace_slug):
    """View details of a specific workspace"""
    workspace = get_object_or_404(Workspace, slug=workspace_slug)
    
    # Check if user is member
    if not workspace.members.filter(id=request.user.id).exists():
        messages.error(request, "You don't have access to this workspace")
        return redirect('workspaces:dashboard')
    
    projects = workspace.projects.all()
    members = workspace.members.all()
    
    # Create a list of members with their roles
    members_with_roles = []
    for member in members:
        membership = WorkspaceMember.objects.get(user=member, workspace=workspace)
        members_with_roles.append({
            'user': member,
            'role': membership.role,
            'role_display': membership.get_role_display(),
            'joined_at': membership.joined_at
        })
    
    # Get member's role
    member_role = WorkspaceMember.objects.get(user=request.user, workspace=workspace).role
    
    context = {
        'workspace': workspace,
        'projects': projects,
        'members_with_roles': members_with_roles,
        'member_role': member_role,
    }
    return render(request, 'workspaces/workspace_detail.html', context)

@login_required
def create_workspace(request):
    """Create a new workspace"""
    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        
        # Create slug
        slug = name.lower().replace(' ', '-')
        
        workspace = Workspace.objects.create(
            name=name,
            slug=slug,
            description=description,
            owner=request.user
        )
        
        # Add owner as member
        WorkspaceMember.objects.create(
            user=request.user,
            workspace=workspace,
            role='owner'
        )
        
        messages.success(request, f'Workspace "{name}" created successfully!')
        return redirect('workspaces:workspace_detail', workspace_slug=workspace.slug)
    
    return render(request, 'workspaces/create_workspace.html')

@login_required
def invite_member(request, workspace_slug):
    """Invite a user to join workspace"""
    workspace = get_object_or_404(Workspace, slug=workspace_slug)
    
    # Check permission
    member = WorkspaceMember.objects.get(user=request.user, workspace=workspace)
    if not member.can_manage_workspace():
        messages.error(request, "You don't have permission to invite members")
        return redirect('workspaces:workspace_detail', workspace_slug=workspace.slug)
    
    if request.method == 'POST':
        email = request.POST.get('email')
        role = request.POST.get('role')
        
        try:
            user = User.objects.get(email=email)
            
            # Check if already member
            if workspace.members.filter(id=user.id).exists():
                messages.error(request, f"{email} is already a member")
            else:
                WorkspaceMember.objects.create(
                    user=user,
                    workspace=workspace,
                    role=role
                )
                messages.success(request, f"{email} has been added to workspace!")
        except User.DoesNotExist:
            messages.error(request, f"User with email {email} not found")
        
        return redirect('workspaces:workspace_detail', workspace_slug=workspace.slug)
    
    return render(request, 'workspaces/invite_member.html', {'workspace': workspace})


