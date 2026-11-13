# Gerenciador de Tarefas (projeto_tasks)

Projeto didático Django: cadastro/login de usuários, tarefas e categorias.

## Como rodar

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows   (Linux/Mac: source .venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env          # Linux/Mac: cp .env.example .env  -> e troque a SECRET_KEY
python manage.py migrate        # cria as tabelas e as categorias iniciais
python manage.py createsuperuser  # opcional, para acessar /admin
python manage.py runserver
```

Acesse http://127.0.0.1:8000/ — crie uma conta em **Cadastre-se** e entre com o e-mail e a senha.

## Testes

```bash
python manage.py test
```

## Rotas

| URL | Descrição |
|---|---|
| `/` | Lista de tarefas (exige login) |
| `/nova/` | Nova tarefa |
| `/<id>/editar/` | Editar tarefa |
| `/categorias/` | Listar/criar/excluir categorias |
| `/usuarios/login/` | Login |
| `/usuarios/cadastro/` | Criar conta |
| `/admin/` | Admin do Django |
