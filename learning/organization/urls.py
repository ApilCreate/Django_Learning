from django.urls import path
from .views import (
    organization_view,
    create_org,
    create_inst,
    create_course,
    organization_list,
    instructor_list,
    course_list,
)

urlpatterns = [
    path('details/', organization_view),
    path('org/create/', create_org),
    path('inst/create/', create_inst),
    path('course/create/', create_course),
    path('org/list/', organization_list),
    path('inst/list/', instructor_list),
    path('course/list/', course_list),
]
