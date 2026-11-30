from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import UserPassesTestMixin, LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DetailView
from rest_framework.generics import CreateAPIView, ListCreateAPIView, RetrieveUpdateDestroyAPIView

from rest_framework.permissions import AllowAny, IsAuthenticated

from accounts.models import Profile
from accounts.forms import CustomUserCreationForm, ProfileCreateForm, ProfileUpdateForm
from accounts.serializers import AccountRegistrationSerializer, AccountSerializer

UserModel = get_user_model()


class ProfileUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Profile
    template_name = 'accounts/profile_update.html'
    form_class = ProfileUpdateForm
    success_url = reverse_lazy('common:home')
    permission_required = 'accounts.change_profile'

    def get_queryset(self):
        return super().get_queryset().filter(user=self.request.user)

class RegisterView(UserPassesTestMixin, SuccessMessageMixin, CreateView):
    form_class = CustomUserCreationForm
    model = UserModel
    template_name = 'accounts/registration.html'
    success_url = reverse_lazy('accounts:login')
    success_message = 'Your account is ready. Sign in to continue.'

    def test_func(self):
        return not self.request.user.is_authenticated

class ProfileDetails(DetailView):
    model = Profile
    template_name = 'accounts/profile_details.html'
    context_object_name = 'profile'

    def get_queryset(self):
        return super().get_queryset().prefetch_related('lessons__skills')


class AccountListCreateAPIView(ListCreateAPIView):
    queryset = UserModel.objects.all()

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return AccountRegistrationSerializer
        return AccountSerializer

    def get_permissions(self):
        permission_classes = [AllowAny] if self.request.method == 'POST' else [IsAuthenticated]
        return [permission() for permission in permission_classes]

    def get_queryset(self):
        if not self.request.user.is_authenticated:
            return UserModel.objects.none()
        return UserModel.objects.filter(pk=self.request.user.pk)


class AccountRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = UserModel.objects.all()
    serializer_class = AccountSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return UserModel.objects.filter(pk=self.request.user.pk)
