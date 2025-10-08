from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),

    # Rotas do app medico
    path('medico/', include('medico.urls')),

    # Rotas de autenticação padrão (login, logout, etc.)
    path('accounts/', include('django.contrib.auth.urls')),

    # Redireciona a raiz "/" para a página principal (lista de médicos)
    path('', RedirectView.as_view(pattern_name='medico_list', permanent=False)),
]
