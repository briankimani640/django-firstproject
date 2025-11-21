from django.shortcuts import render
from django.http import HttpResponse

from blog.models import Post

# Create your views here.
# Create views as simple functions

def home(request): #request is simply a parameter that caters for the action to be handled  : default is get
    # ORM methods to query my database model
    # quering for the post records
    # Object Relational Mapper (OOP Classes as database tables, rows as objects, columns as attributes)
    # ORM simply abstract sql commands as methods
    # object.all() : sselects all records from a specific table

    posts = Post.objects.all()
    # render the html to showcase the posts or send a  httpresponse
    return render(request, "home.html", {"posts" : posts})

