from django.contrib import admin
from .models import location, Feed, Item

admin.site.register(Item)
admin.site.register(location)
admin.site.register(Feed)


