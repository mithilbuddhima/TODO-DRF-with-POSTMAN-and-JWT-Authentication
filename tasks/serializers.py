from rest_framework import serializers
from .models import Task, User, TaskAssignment

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['taskID', 'title', 'content', 'completed', 'date_created', 'date_updated', 'reminder_time', 'priority', 'userID']


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['userID', 'first_name', 'last_name', 'username', 'mobile_no', 'nic', 'date_joined']


class TaskAssignmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = TaskAssignment
        fields = ['task_assign_id', 'taskID', 'userID']