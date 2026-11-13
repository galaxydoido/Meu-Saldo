from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class CadastroLoginTests(TestCase):
    dados = {
        'nome': 'Maria Silva',
        'email': 'Maria@Exemplo.com',
        'senha': 'Senha-Forte-123',
        'confirmar_senha': 'Senha-Forte-123',
    }

    def test_telas_abrem(self):
        for nome in ('login', 'cadastro'):
            self.assertEqual(self.client.get(reverse(nome)).status_code, 200)

    def test_cadastro_cria_usuario_com_senha_criptografada(self):
        r = self.client.post(reverse('cadastro'), self.dados)
        self.assertRedirects(r, reverse('login'))
        u = User.objects.get(username='maria@exemplo.com')
        self.assertEqual(u.first_name, 'Maria Silva')
        self.assertNotEqual(u.password, self.dados['senha'])
        self.assertTrue(u.check_password(self.dados['senha']))

    def test_senhas_diferentes(self):
        r = self.client.post(reverse('cadastro'), {**self.dados, 'confirmar_senha': 'outra'})
        self.assertContains(r, 'As senhas não coincidem.')
        self.assertEqual(User.objects.count(), 0)

    def test_email_duplicado(self):
        self.client.post(reverse('cadastro'), self.dados)
        r = self.client.post(reverse('cadastro'), self.dados)
        self.assertContains(r, 'Já existe uma conta com este e-mail.')

    def test_senha_fraca(self):
        r = self.client.post(reverse('cadastro'), {**self.dados, 'senha': '123', 'confirmar_senha': '123'})
        self.assertEqual(User.objects.count(), 0)
        self.assertEqual(r.status_code, 200)

    def test_login_e_logout(self):
        self.client.post(reverse('cadastro'), self.dados)
        r = self.client.post(reverse('login'), {'username': 'MARIA@exemplo.com', 'password': self.dados['senha']})
        self.assertRedirects(r, reverse('lista_tarefas'))
        self.client.post(reverse('logout'))
        self.assertRedirects(self.client.get(reverse('lista_tarefas')),
                             reverse('login') + '?next=/')

    def test_login_invalido(self):
        r = self.client.post(reverse('login'), {'username': 'x@x.com', 'password': 'errada'})
        self.assertContains(r, 'E-mail ou senha inválidos.')

    def test_next_externo_e_ignorado(self):
        User.objects.create_user('a@a.com', password='Senha-Forte-123')
        r = self.client.post(reverse('login'), {
            'username': 'a@a.com', 'password': 'Senha-Forte-123', 'next': 'https://evil.com/'})
        self.assertRedirects(r, reverse('lista_tarefas'))
