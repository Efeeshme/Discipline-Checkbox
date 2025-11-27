from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("done/<int:pk>/", views.habit_done, name="habit_done"),
    path("notdone/<int:pk>/", views.habit_notdone, name="habit_notdone"),
    path("delete/<int:pk>/", views.habit_delete, name="habit_delete"),
]