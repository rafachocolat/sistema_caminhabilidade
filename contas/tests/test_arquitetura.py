import inspect
from django.test import TestCase
from django.urls import get_resolver
from django.views import View

import contas.views
import alertas.views
import pontos_apoio.views
import mapas.views
import grupos.views


class ArquiteturaTest(TestCase):
    """Testes que garantem o cumprimento das regras arquiteturais de labiv20262."""

    def test_todas_as_views_herdam_diretamente_de_view(self):
        """Toda classe que termina em 'View' deve herdar de django.views.View."""
        modulos = [contas.views, alertas.views, pontos_apoio.views, mapas.views, grupos.views]

        for mod in modulos:
            for nome, obj in inspect.getmembers(mod, inspect.isclass):
                if nome.endswith('View'):
                    self.assertTrue(
                        issubclass(obj, View),
                        f"A classe {nome} no módulo {mod.__name__} não herda de django.views.View!"
                    )

    def test_todas_as_rotas_usam_views_baseadas_em_classe(self):
        """Nenhuma rota do sistema (exceto admin e built-ins) pode ser function-based view."""
        resolver = get_resolver()

        def verificar_padroes(urlpatterns):
            for pattern in urlpatterns:
                if hasattr(pattern, 'url_patterns'):
                    verificar_padroes(pattern.url_patterns)
                elif hasattr(pattern, 'callback'):
                    cb = pattern.callback
                    modulo = getattr(cb, '__module__', '')
                    # Ignora rotas do Django Admin, contenttypes e static
                    if 'admin' in modulo or 'contenttypes' in modulo or modulo.startswith('django.views'):
                        continue
                    # Em Django, View.as_view() adiciona o atributo view_class
                    self.assertTrue(
                        hasattr(cb, 'view_class'),
                        f"A rota {pattern} usa função em vez de View baseada em classe (as_view)!"
                    )

        verificar_padroes(resolver.url_patterns)
