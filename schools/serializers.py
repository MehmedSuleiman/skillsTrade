from rest_framework import serializers
from schools.models import School, Course

class SchoolSerializer(serializers.ModelSerializer):
    class Meta:
        model = School
        exclude = ('user', 'views', 'slug')
        read_only_fields = ('is_active', 'is_verified')

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        exclude = ('school', 'views', 'slug')
        read_only_fields = ('is_active', 'id', 'created_at', 'updated_at')
