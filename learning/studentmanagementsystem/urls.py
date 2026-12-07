
from django.urls import path
from . import views

urlpatterns = [

    path("departments/", views.department_list),
    path("departments/<int:pk>/", views.department_detail),
    path("students/", views.student_list),
    path("students/<int:pk>/", views.student_detail),
    path("courses/", views.course_list),
    path("courses/<int:pk>/", views.course_detail),

]
