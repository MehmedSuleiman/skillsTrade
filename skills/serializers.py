from rest_framework import serializers
from skills.models import Skill

class SkillsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        exclude = ('user', 'views', 'slug')
        read_only_fields = ('is_active',)
