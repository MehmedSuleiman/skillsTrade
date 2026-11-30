from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.db.models import Q, F
from django.urls import reverse, reverse_lazy
from django.views.generic import ListView, FormView, CreateView, DetailView, UpdateView, DeleteView
from rest_framework.exceptions import ValidationError
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.permissions import IsAuthenticated, DjangoModelPermissions

from common.forms import SearchForm
from .models import Lesson
from .forms import LessonCreateForm, LessonUpdateForm
from .serializers import LessonSerializer


class LessonsListView(ListView, FormView):
    model = Lesson
    template_name = 'lessons/lessons.html'
    form_class = SearchForm
    paginate_by = 15
    ordering = ['-views']


    def get_queryset(self):
        queryset = super().get_queryset()
        search_form = SearchForm(self.request.GET or None)

        if search_form.is_valid():
            queryset = queryset.filter(
                Q(title__icontains=search_form.cleaned_data['query'])
                |
                Q(description__icontains=search_form.cleaned_data['query'])
                |
                Q(skills__name__icontains=search_form.cleaned_data['query'])
            )

        return queryset

class LessonDetail(DetailView):
    model = Lesson
    template_name = 'lessons/lesson_detail.html'

    def get_queryset(self):
        return super().get_queryset().prefetch_related('skills').order_by(
            '-views')

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        Lesson.objects.filter(pk=obj.pk).update(views=F('views') + 1)
        return obj

class LessonCreate(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Lesson
    form_class = LessonCreateForm
    template_name = 'lessons/lesson_create.html'
    permission_required = 'lessons.add_lesson'
    def form_valid(self, form):
        form.instance.profile = self.request.user.profile
        response = super().form_valid(form)
        messages.success(self.request, "Lesson successfully created")
        return response

    def get_success_url(self):
        return reverse('accounts:profile-detail', kwargs={'slug': self.object.profile.slug})

class LessonUpdate(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Lesson
    form_class = LessonUpdateForm
    template_name = 'lessons/update_lesson.html'
    permission_required = 'lessons.change_lesson'
    def get_queryset(self):
        return super().get_queryset().filter(profile__user=self.request.user)

    def get_success_url(self):
        return reverse('lessons:detail', kwargs={'slug': self.object.slug})


class LessonDelete(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Lesson
    template_name = 'lessons/delete_lesson.html'
    success_url = reverse_lazy('common:home')
    permission_required = 'lessons.delete_lesson'

    def get_queryset(self):
        return super().get_queryset().filter(profile__user=self.request.user)


class LessonListCreateAPIView(ListCreateAPIView):
    permission_classes = [IsAuthenticated, DjangoModelPermissions]
    queryset = Lesson.objects.select_related('profile__user').prefetch_related('skills')
    serializer_class = LessonSerializer
    filterset_fields = ['title', 'duration_weeks']
    search_fields = ['title', 'description', 'skills__name']
    ordering_fields = ['created_at', 'duration_weeks', 'title']

    def perform_create(self, serializer):
        profile = getattr(self.request.user, 'profile', None)
        if profile is None:
            raise ValidationError({'profile': 'Create a profile before posting a lesson.'})
        serializer.save(profile=profile)


class LessonRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated, DjangoModelPermissions]
    queryset = Lesson.objects.select_related('profile__user').prefetch_related('skills')
    serializer_class = LessonSerializer

    def get_queryset(self):
        return super().get_queryset().filter(profile__user=self.request.user)
