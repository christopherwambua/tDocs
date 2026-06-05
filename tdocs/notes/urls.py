from django.urls import path
from .views import NotesList

#in app urls

urlpatterns=[
    path("notes/", NotesList.as_view())
]