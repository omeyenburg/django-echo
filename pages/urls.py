from django.urls import path

from .views import home_page_view, requests_page_view

urlpatterns = [
    path("", home_page_view),
    path("requests/", requests_page_view),
]
