from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.core.paginator import Paginator
from django.db.models import Q, F
from django.http import HttpRequest, HttpResponse, HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse, reverse_lazy
from django.views.generic import DetailView, CreateView, UpdateView, DeleteView, ListView, FormView
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView, ListAPIView
from rest_framework.permissions import IsAuthenticated, DjangoModelPermissions
from .serializers import SchoolSerializer, CourseSerializer

from common.forms import SearchForm
from schools.forms import SchoolUpdateForm, CourseCreatingForm, CourseUpdateForm
from schools.models import School, Course

UserModel = get_user_model()

def schools_home_view(request : HttpRequest) -> HttpResponse:
    schools = School.objects.all().prefetch_related('skills').order_by('-views')
    search_form = SearchForm(request.GET or None)

    if request.method == 'GET' and search_form.is_valid():
        schools = schools.filter(
            Q(name__icontains=search_form.cleaned_data['query'])
                |
            Q(description__icontains=search_form.cleaned_data['query'])
        )

    page = request.GET.get('page', 1)
    paginator = Paginator(schools, 15)
    page_obj = paginator.get_page(page)


    context = {
        'schools': schools,
        'search_form': search_form,
        'page_obj': page_obj,
    }
    return render(request, 'schools/schools.html', context)

class SchoolDetailView(DetailView):
    model = School
    template_name = 'schools/school_detail.html'

    def get_queryset(self):
        return super().get_queryset().prefetch_related('skills', 'courses').order_by(
            '-views')

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        School.objects.filter(pk=obj.pk).update(views=F('views') + 1)
        return obj

class SchoolUpdate(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = School
    form_class = SchoolUpdateForm
    template_name = 'schools/school_edit.html'
    permission_required = 'schools.change_school'

    def get_success_url(self):
        return reverse('schools:detail', kwargs={'slug': self.object.slug})

    def get_queryset(self):
        return super().get_queryset().filter(user=self.request.user)


class SchoolDelete(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = School
    template_name = 'schools/confirm_delete.html'
    success_url = reverse_lazy('schools:schools_home')
    permission_required = 'schools.delete_school'

    def get_queryset(self):
        return super().get_queryset().filter(user=self.request.user)

    def form_valid(self, form):
        success_url = self.get_success_url()
        user = UserModel.objects.get(pk = self.request.user.pk)
        self.object.delete()
        user.delete()
        return HttpResponseRedirect(success_url)

class CourseListView(ListView, FormView):
    model = Course
    template_name = 'schools/courses/course_list.html'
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
                Q(school__name__icontains=search_form.cleaned_data['query'])
            )

        return queryset


class CourseDetailView(DetailView):
    model = Course
    template_name = 'schools/courses/course_detail.html'

    def get_queryset(self):
        return super().get_queryset().select_related('school').prefetch_related('skills')

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        Course.objects.filter(pk=obj.pk).update(views=F('views') + 1)
        return obj

class CourseCreate(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Course
    form_class = CourseCreatingForm
    template_name = 'schools/courses/course_create.html'
    permission_required = 'schools.add_course'

    def get_school(self):
        return get_object_or_404(School, slug=self.kwargs['school_slug'], user=self.request.user)

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        school = self.get_school()
        if school:
            form.fields['school'].initial = school.pk
            form.fields['school'].disabled = True
        return form

    def form_valid(self, form):
        school = self.get_school()
        if school:
            form.instance.school = school
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['school'] = self.get_school()
        return context

    def get_success_url(self):
        return reverse('schools:course_detail', kwargs={'slug': self.object.slug})


class CourseUpdate(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Course
    form_class = CourseUpdateForm
    template_name = 'schools/courses/course_edit.html'
    permission_required = 'schools.change_course'

    def get_queryset(self):
        return super().get_queryset().filter(school__user=self.request.user).select_related('school')

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['school'].queryset = School.objects.filter(user=self.request.user)
        form.fields['school'].disabled = True
        return form

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['school'].queryset = School.objects.filter(user=self.request.user)
        form.fields['school'].disabled = True
        return form

    def get_success_url(self):
        return reverse('schools:course_detail', kwargs={'slug': self.object.slug})


class CourseDelete(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Course
    template_name = 'schools/courses/course_confirm_delete.html'
    permission_required = 'schools.delete_course'

    def get_queryset(self):
        return super().get_queryset().filter(school__user=self.request.user).select_related('school')

    def get_success_url(self):
        return reverse('schools:detail', kwargs={'slug': self.object.school.slug})


class SchoolListCreateAPIView(ListAPIView):
    queryset = School.objects.select_related('user').prefetch_related('skills')
    serializer_class = SchoolSerializer
    filterset_fields = ['name']
    search_fields = ['name', 'description']
    ordering_fields = ['views', 'name']

class SchoolRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated, DjangoModelPermissions]
    queryset = School.objects.select_related('user').prefetch_related('skills')
    serializer_class = SchoolSerializer

    def get_queryset(self):
        return School.objects.select_related('user').prefetch_related('skills').filter(user=self.request.user)


class CourseListCreateAPIView(ListCreateAPIView):
    permission_classes = [IsAuthenticated, DjangoModelPermissions]
    queryset = Course.objects.select_related('school').prefetch_related('skills')
    serializer_class = CourseSerializer
    filterset_fields = ['title', 'school']
    search_fields = ['title', 'description']
    ordering_fields = ['views', 'title']

    def perform_create(self, serializer):
        school = get_object_or_404(School, user=self.request.user)
        serializer.save(school=school)

class CourseRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated, DjangoModelPermissions]
    queryset = Course.objects.select_related('school').prefetch_related('skills')
    serializer_class = CourseSerializer

    def get_queryset(self):
        return Course.objects.select_related('school').prefetch_related('skills').filter(school__user=self.request.user)


