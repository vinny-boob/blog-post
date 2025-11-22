from django.urls import path
from . views import *
urlpatterns=[
    path('',Home,name='home'),
    path('create/',CreatePost.as_view(), name='create'),
    path('posts/',listpost.as_view(),name='post-posts')
]