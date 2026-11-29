from django.urls import path

from skills import views

app_name='skills'
urlpatterns = [
    path('', views.SkillsListCreateAPIView.as_view(), name='APIListCreateSkills'),
    path('<int:pk>/', views.SkillRetrieveUpdateDestroyAPIView.as_view(), name='APIRetrieveUpdateDestroySkill'),
    path("detail/<slug:slug>", views.SkillDetail.as_view(), name='detail'),
    path("create-skill/", views.SkillCreate.as_view(), name="create-skill"),
    path("edit-skill/<slug:slug>/", views.SkillUpdate.as_view(), name="update-skill"),
    path("delete-skill/<slug:slug>/", views.SkillDelete.as_view(), name="delete-skill"),
    path("<str:skills_type>/", views.skills_type_view , name="skills_type"),

]
