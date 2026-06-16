from django.urls import path

from service.views import *

urlpatterns = [
    path("location/search/", LocationSearchView.as_view(), name="location_search")
]
