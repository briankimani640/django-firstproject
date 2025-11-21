from django.contrib import admin
# import models to be registred for this app
from .models import Post

# Register your models here.

class postAdmin(admin.ModelAdmin):
    list_display = ("title" , "body") # display options on the interface for the saved dataset
    search_fields = ("title",) #defines a search field term for our admins in terms listings

    
admin.site.register(Post) 