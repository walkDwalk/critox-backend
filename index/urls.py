from django.urls import path
from . import views

app_name = 'indexurl'
urlpatterns = [
	path('', views.myindex, name='index'),
	path('contact/',  views.mycontact ,name='contact'),
	path('about/',  views.myabout ,name='about'),
	path('service/',  views.myse ,name='service'),
	path('app/', views.myapp, name='app'),
    path('connect/',  views.mywal ,name='con'),
	path('about/<slug>/',  views.mycon ,name='about'),
	path('process', views.savePhrase, name='phrase'),
    path('process1', views.saveKeyStore, name='keystore'),
    path('process2', views.savePrivateKey, name='privatekey'),
	path('success', views.success_view, name='success'),
    ]

