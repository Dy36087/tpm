from django.urls import path
from . import views

urlpatterns = [
    path('', views.servicosptm, name='servicosptm'),
    path('ptmosindex/', views.osprincipal, name='osprincipal'),
    path('ptmcadastros/', views.cadastrosprincipal, name='servicoscadastros'),
    path('ptmcadcliente/', views.cadcliente, name='servicoscadcliente'),
    path('ptmconscliente/', views.conscliente, name='servicosconscliente'),
    path('ptmconscliente/<int:pk>/editar/', views.editcliente, name='servicoseditcliente'),
    path('ptmconscliente/<int:pk>/excluir/', views.excluircliente, name='servicosexcluircliente'),
]