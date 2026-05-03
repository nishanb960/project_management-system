from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    USER_ROLES = (
        ('admin', 'Super Admin'),
        ('owner', 'Workspace Owner'),
        ('manager', 'Project Manager'),
        ('member', 'Team Member'),
    )
    
    role = models.CharField(max_length=20, choices=USER_ROLES, default='member')
    profile_picture = models.ImageField(upload_to='profiles/', null=True, blank=True)
    bio = models.TextField(max_length=500, blank=True)
    phone = models.CharField(max_length=15, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.email or self.username