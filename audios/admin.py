
from django.contrib import admin
from .models import (
    Music,
    Album,
    Artist,
    Categoris,
    Futured,
    Music_File,
    Collections
    # olisa
)
    

# Register your models here.

# class Album_admin(admin.ModelAdmin):
class Music_Inline(admin.StackedInline):
    model = Music
    extra = 0

class Future_Inline(admin.StackedInline):
    model = Futured
    # fields = ['artist', 'music', ]
    extra = 0

class Music_File_(admin.StackedInline):
    model = Music_File
    fields = ['file', 'music']

class Collection_Inline(admin.StackedInline):
    model = Collections
    fields = ['name', 'categoris']
    extra = 1
    
##todo:: admin class defination section 
class Music_file_admin(admin.ModelAdmin):
    fileds = ['file', 'music']

class Music_admim(admin.ModelAdmin):
    inlines = [Future_Inline, Music_File_]
    fields = ['name', 'categoris', 'album', 'poster', 'collections']

class Album_admin(admin.ModelAdmin):
    inlines = [Music_Inline]
    readonly_fields = ['Number_of_related_music']
    fields = ['name','Number_of_related_music' ]

class Collection_admin(admin.ModelAdmin):
    # inlines = [Music_Inline]
    fields = ['name', 'categoris']

class Artist_admin(admin.ModelAdmin):
    fields = ['name',  ]
    inlines = [Future_Inline]
    
class Categoris_admin(admin.ModelAdmin):
    fields = ['genres']
    inlines = [Music_Inline, Collection_Inline]
    
    

    
#!here you register the model and it admin class that show how it should represent
admin.site.register(Album, Album_admin) 
admin.site.register(Collections, Collection_admin)
admin.site.register(Music, Music_admim)
admin.site.register(Music_File, Music_file_admin)
admin.site.register([Futured,])
admin.site.register(Artist, Artist_admin)
admin.site.register(Categoris, Categoris_admin)


    