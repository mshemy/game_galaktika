import requests
from django.contrib.auth.decorators import login_required, permission_required
from django.http import HttpResponse, HttpResponseNotFound, Http404, HttpResponseRedirect, HttpResponsePermanentRedirect
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.template.loader import render_to_string
from django.template.defaultfilters import slugify
from django.views.generic import TemplateView, ListView, DetailView, FormView, CreateView, UpdateView

from .forms import AddGameForm, UploadFileForm
from .models import Game, Category, TagPost, UploadFiles
from .utils import DataMixin
from .forms import GPTQueryForm
from .yandex_gpt import ask_yandex_gpt


# game/views.py
@login_required
def gpt_assistant(request):
    response_text = None

    if request.method == 'POST':
        form = GPTQueryForm(request.POST)
        if form.is_valid():
            # 🔍 Получаем и очищаем данные
            query = form.cleaned_data['query'].strip()
            system_prompt = form.cleaned_data.get('system_prompt', '').strip()

            # 🔍 Если вопрос пустой — не отправляем запрос
            if query:
                response_text = ask_yandex_gpt(query, system_prompt or "Ты полезный помощник.")
            else:
                response_text = "❌ Пожалуйста, введите вопрос."
    else:
        form = GPTQueryForm()

    return render(request, 'game/gpt_assistant.html', {
        'title': 'ИИ-помощник',
        'menu': menu,
        'form': form,
        'response': response_text,
    })


menu = [{'title': "О продукте", 'url_name': 'about'},
        {'title': "Добавить игру", 'url_name':'add_game'},
        {'title': "Контакты", 'url_name':'contact'},
        {'title': "Войти", 'url_name': 'login'},
]


data_db = [
    {'id': 1, 'title': 'Код галактики', 'content':'''<h1>Код галактики</h1> Код галактики — это не просто игра. 
    Это твоя личная космическая одиссея, где каждый игрок становится архитектором собственной судьбы среди звёзд!Присоединяйся к миллионам игроков уже сегодня. Твоя космическая история начинается здесь и сейчас!''', 'is_published': True},
    {'id': 2, 'title': 'Почему именно код галактики?', 'content':'Играйте бесплатно. Открытый мир. Сообщество', 'is_published': False},
    {'id': 3, 'title': 'Отзывы', 'content':'Отзывы на игру', 'is_published': True},
]




def index(request):
    posts= Game.published.all()

    data = {
        'title': 'Главная страница',
        'menu': menu,
        'posts': posts,
        'cat_selected': 0,
    }
    return render(request, 'game/index.html', context=data)


#def handle_uploaded_file(f):
#    with open(f"uploads/{f.name}", "wb+") as destination:
#        for chunk in f.chunks():
#            destination.write(chunk)

@login_required
def about(request):
    if request.method == "POST":
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            fp = UploadFiles(file=form.cleaned_data['file'])
            fp.save()
    else:
        form = UploadFileForm()
    return render(request, 'game/about.html',
            {'title': 'О продукте', 'menu': menu, 'form': form})

def show_post(request, post_slug):
    post = get_object_or_404(Game, slug=post_slug)

    data = {
        'title': post.title,
        'menu': menu,
        'post': post,
        'cat_selected': 1,
    }

    return render(request, 'game/post.html', context=data)

@login_required
@permission_required('game.add_game', raise_exception=True)
def add(request):
    if request.method == 'POST':
        form = AddGameForm(request.POST, request.FILES)
        if form.is_valid():
            game = form.save(commit=False)
            game.author = request.user
            game.save()
            return redirect('index')
    else:
        form = AddGameForm()

    data = {
        'menu': menu,
        'title': 'Добавление игры',
        'form': form
    }
    return render(request, 'game/add.html', data)


def contact(request):
    return render(request, 'game/contacts.html', {
        'title': 'Контакты',
        'menu': menu,
    })

def login(request):
    return HttpResponse("Войти")

def show_category(request, cat_slug):
    category = get_object_or_404(Category, slug=cat_slug)
    posts = Game.published.filter(cat_id=category.pk)
    data = {
        'title':f'Рубрика: {category.name}',
        'menu': menu,
        'posts': posts,
        'cat_selected': category.pk,
    }
    return render(request, 'game/index.html', context=data)

def page_not_found(request, exception):
    return HttpResponseNotFound("<h1>Страница не найдена</h1>")

def show_tag_postlist(request, tag_slug):
    tag = get_object_or_404(TagPost, slug=tag_slug)
    posts =tag.tags.filter(is_published=Game.Status.PUBLISHED)

    data = {
        'title': f'Тег: {tag.tag}',
        'menu': menu,
        'posts': posts,
        'cat_selected': None,
    }
    return render(request, 'game/index.html', context=data)


