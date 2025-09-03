from django.urls import path
from .views import PostView, DetailPost

app_name = 'posts'

urlpatterns = [
    path('', PostView.as_view(), name='list-post'),
    path('<int:id>/', DetailPost.as_view(), name='list-detail'),
]