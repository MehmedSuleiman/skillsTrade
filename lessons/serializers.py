from rest_framework import serializers

from lessons.models import Lesson


class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        exclude = ('profile', 'views', 'slug')
        read_only_fields = ['id', 'created_at', 'updated_at']
