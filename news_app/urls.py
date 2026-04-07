from django.urls import path
from .views import news_list,news_detail,ContactPageView,HomePageView,LocalNewsView,XorijNewsView,TexnologiyaNewsView,SportNewsView,NewsUpdateView,NewsDeleteView,NewsCreateView,admin_pageView

urlpatterns = [
    path('',HomePageView.as_view(),name='home_page'),
    path('news/', news_list ,name="all_news_list"),
    path('news/create/',NewsCreateView.as_view(),name='news_create'),
    path('news/<slug:news>/', news_detail,name="news_detail_page"),
    path('news/<slug>/edit/', NewsUpdateView.as_view(), name='news_update'),
    path('news/<slug>/delete/', NewsDeleteView.as_view(), name='news_delete'),
    path('contact-us/',ContactPageView.as_view(),name='contact_page'),
    path('local-news/', LocalNewsView.as_view(), name='local_news_page'),
    path('xorij-news',XorijNewsView.as_view(),name="xorij_news_page"),
    path('sport-news/', SportNewsView.as_view(), name="sport_news_page"),
    path('texnologiya-news/',TexnologiyaNewsView.as_view(),name="texnologiya_news_page"),
    path('adminpage/',admin_pageView,name='admin_page')
]
