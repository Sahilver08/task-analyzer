# backend/tasks/serializers.py
from rest_framework import serializers

class TaskSerializer(serializers.Serializer):
    id = serializers.IntegerField(required=False)  # optional id for dependencies
    title = serializers.CharField()
    due_date = serializers.CharField(required=False, allow_blank=True)  # accept string YYYY-MM-DD
    estimated_hours = serializers.FloatField(required=False)
    importance = serializers.FloatField(required=False)
    dependencies = serializers.ListField(
        child=serializers.IntegerField(), required=False, allow_empty=True
    )
