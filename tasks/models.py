from django.db import models
from django.contrib.auth.models import AbstractUser, Group, Permission


class User(AbstractUser):
    mobile_no = models.CharField(max_length=15, null=True, blank=True)
    nic = models.CharField(max_length=15, null=True, blank=True)
    date_joined = models.DateTimeField(auto_now_add=True)


    groups = models.ManyToManyField(Group, related_name='custom_user_groups', blank=True)
    user_permissions = models.ManyToManyField(Permission, related_name='custom_user_permissions', blank=True)

    def __str__(self):
        return self.username


class Task(models.Model):
    HIGH = 'High'
    MEDIUM = 'Medium'
    LOW = 'Low'
    PRIORITY_CHOICES = [
        (HIGH, 'High'),
        (MEDIUM, 'Medium'),
        (LOW, 'Low'),
    ]

    taskID = models.AutoField(primary_key=True)
    title = models.CharField(max_length=255)
    content = models.TextField()
    completed = models.BooleanField(default=False)
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)
    reminder_time = models.DateTimeField(null=True, blank=True)
    priority = models.CharField(max_length=6, choices=PRIORITY_CHOICES, default=MEDIUM)
    userID = models.ForeignKey(User, related_name='tasks', on_delete=models.CASCADE)

    def __str__(self):
        return self.title


class TaskAssignment(models.Model):
    task_assign_id = models.AutoField(primary_key=True)
    taskID = models.ForeignKey(Task, related_name='assignments', on_delete=models.CASCADE)
    userID = models.ForeignKey(User, related_name='assigned_tasks', on_delete=models.CASCADE)

    def __str__(self):
        return f"Task {self.taskID.title} assigned to {self.userID.username}"