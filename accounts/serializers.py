from django.contrib.auth import get_user_model, password_validation
from rest_framework import serializers

User = get_user_model()


class AccountRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, style={'input_type': 'password'})

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password', 'is_school']
        read_only_fields = ['id']

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError('An account with this email already exists.')
        return value

    def validate_password(self, value):
        password_validation.validate_password(
            value,
            user=User(
                username=self.initial_data.get('username', ''),
                email=self.initial_data.get('email', ''),
            ),
        )
        return value

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class AccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'is_school', 'date_joined']
        read_only_fields = ['id', 'is_school', 'date_joined']

    def validate_email(self, value):
        existing_users = User.objects.filter(email__iexact=value).exclude(pk=self.instance.pk)
        if existing_users.exists():
            raise serializers.ValidationError('An account with this email already exists.')
        return value
