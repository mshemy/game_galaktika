from django.urls import path, re_path, register_converter
from . import views
from . import converters


register_converter(converters.FourDigitYearConverter, "year4")

urlpatterns = [
    path('', views.index, name = 'index'),
    path('about/', views.about, name = 'about'),
    path('add/', views.add, name='add_game'),
    path('contact/', views.contact, name='contact'),
    path('login/', views.login, name='login'),
    path ('post/<slug:post_slug>/', views.show_post, name = 'post'),
    path ('category/<slug:cat_slug>/', views.show_category, name = 'category'),
    path('tag/<slug:tag_slug>/', views.show_tag_postlist, name='tag'),
    path('gpt/', views.gpt_assistant, name='gpt_assistant'),
]
