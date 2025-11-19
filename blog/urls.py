from django.urls import path
from . import views

## register our view actions as routes
urlpatterns = [
    # root route
    path("", views.home, name="home"),
    # add more routes
]


# we register apps routes to the main projects routes
# http://127.0.0.1:8000/ : base urlpatterns
# the base url has a default route : blank route: root route: ""
