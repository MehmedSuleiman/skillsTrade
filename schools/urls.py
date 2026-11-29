from django.urls import path, include

from schools import views

app_name = 'schools'
urlpatterns = [
    path('', views.SchoolListCreateAPIView.as_view(), name='api_school_list_create'),
    path('<int:pk>/', views.SchoolRetrieveUpdateDestroyAPIView.as_view(), name='api_school_detail'),
    path('home/', views.schools_home_view, name='schools_home'),
    path('detail/<slug:slug>/', views.SchoolDetailView.as_view(), name='detail'),
    path('update/<slug:slug>/', views.SchoolUpdate.as_view(), name='update_school'),
    path('delete/<slug:slug>/', views.SchoolDelete.as_view(), name='delete_school'),
    path('courses/', include([
        path('', views.CourseListCreateAPIView.as_view(), name='api_course_list_create'),
        path('<int:pk>/', views.CourseRetrieveUpdateDestroyAPIView.as_view(), name='api_course_detail'),
        path('home/', views.CourseListView.as_view(), name='course_list'),
        path('school/<slug:school_slug>/create/', views.CourseCreate.as_view(), name='school_course_create'),
        path('<slug:slug>/edit/', views.CourseUpdate.as_view(), name='course_update'),
        path('<slug:slug>/delete/', views.CourseDelete.as_view(), name='course_delete'),
        path('<slug:slug>/', views.CourseDetailView.as_view(), name='course_detail'),
    ]))
]
