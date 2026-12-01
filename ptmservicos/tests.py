from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AcessoCadastrosTests(TestCase):
    def setUp(self):
        self.comum = User.objects.create_user("comum", password="x")
        self.admin = User.objects.create_user("admin", password="x", is_staff=True)

    def test_usuario_comum_nao_acessa_cadastros(self):
        self.client.force_login(self.comum)
        for nome in ["servicoscadastros", "servicoscadcliente", "servicosconscliente"]:
            self.assertEqual(self.client.get(reverse(nome)).status_code, 403)
        resposta = self.client.get(reverse("servicosptm"))
        self.assertNotContains(resposta, "CADASTROS")

    def test_administrador_acessa_cadastros(self):
        self.client.force_login(self.admin)
        self.assertEqual(self.client.get(reverse("servicoscadastros")).status_code, 200)
        self.assertContains(self.client.get(reverse("servicosptm")), "CADASTROS")

    def test_anonimo_redirecionado(self):
        self.assertEqual(self.client.get(reverse("servicoscadastros")).status_code, 302)
