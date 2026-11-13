# Meu Saldo: Inteligência financeira para a nova geração

Plataforma web **educativa** de organização financeira para jovens e adolescentes: registrar ganhos e gastos, definir limites e metas e aprender a lidar com dinheiro desde cedo, **sem realizar transações financeiras reais**.

> **Status do projeto: em desenvolvimento.** Hoje estão prontos o **cadastro** e o **login** de usuários. As demais funcionalidades já foram especificadas na documentação, mas ainda **não estão implementadas** (veja a tabela em [Funcionalidades](#funcionalidades)).

Projeto da disciplina de Projeto de Desenvolvimento de Software (PDS 2026) — IFRN, Campus São Gonçalo do Amarante.

---

## Sumário

1. [Descrição](#descrição)
2. [Objetivos](#objetivos)
3. [Funcionalidades](#funcionalidades)
4. [Tecnologias utilizadas](#tecnologias-utilizadas)
5. [Pré-requisitos](#pré-requisitos)
6. [Instalação e execução](#instalação-e-execução)
7. [Testes automatizados](#testes-automatizados)
8. [Rotas disponíveis](#rotas-disponíveis)
9. [Estrutura do projeto](#estrutura-do-projeto)
10. [Problemas comuns](#problemas-comuns)
11. [Próximos passos](#próximos-passos)
12. [Equipe](#equipe)

---

## Descrição

Muitos jovens começam a usar crédito sem preparo e sem educação financeira, o que muitas vezes leva ao endividamento e à perda do controle do orçamento. Aplicativos como Mobills e Organizze são referência em controle financeiro, mas miram o público adulto e não têm uma abordagem educativa nem uma linguagem pensada para os mais jovens.

O **Meu Saldo** propõe uma ferramenta prática, acessível e educativa para acompanhar ganhos e gastos de perto, incentivando o consumo consciente. A interface usa pequenos "empurrões" digitais (Teoria do Nudge, de Thaler e Sunstein): alertas preventivos e metas visuais que orientam o jovem sem limitar sua autonomia.

**Fora do escopo:** consultoria financeira personalizada, transferência de valores e integração com contas bancárias.

## Objetivos

**Objetivo geral:** desenvolver uma plataforma web educativa voltada à organização financeira de jovens.

**Objetivos específicos:**

- Permitir o registro de receitas e despesas;
- Classificar os gastos por categorias;
- Exibir dashboards com gráficos e resumos financeiros;
- Implementar alertas quando limites forem atingidos;
- Desenvolver simulador de juros simples e compostos;
- Oferecer conteúdos educativos sobre finanças pessoais;
- Criar e acompanhar metas financeiras;
- Garantir a segurança e a privacidade dos dados dos usuários (LGPD, com atenção ao Art. 14 sobre dados de adolescentes).

## Funcionalidades

Os códigos (RF) são os requisitos funcionais da documentação do projeto.

| Código | Funcionalidade | Situação |
|---|---|---|
| RF01 | Cadastro de usuário (nome, e-mail, senha e confirmação, com validação de senha e e-mail único) | ✅ Disponível — *falta o campo data de nascimento* |
| RF02 | Login com e-mail e senha, "lembrar de mim" e logout | ✅ Disponível — *faltam a redefinição de senha por e-mail e o bloqueio após 5 tentativas inválidas* |
| RF03 | Registro de receitas | ⏳ Planejado — ainda não implementado |
| RF04 | Registro de despesas | ⏳ Planejado — ainda não implementado |
| RF05 | Categorização de receitas e despesas | ⏳ Planejado — ainda não implementado |
| RF06 | Dashboard com gráficos e resumos financeiros | ⏳ Planejado — ainda não implementado |
| RF07 | Definição de limites de gastos por categoria | ⏳ Planejado — ainda não implementado |
| RF08 | Alertas de limite atingido (aviso aos 80% e aos 100%) | ⏳ Planejado — ainda não implementado |
| RF09 | Simulador de juros simples e compostos | ⏳ Planejado — ainda não implementado |
| RF10 | Conteúdos educativos sobre finanças | ⏳ Planejado — ainda não implementado |
| RF11 | Metas financeiras com barra de progresso | ⏳ Planejado — ainda não implementado |
| RF12 | Vínculo entre adolescente e responsável legal | ⏳ Planejado — ainda não implementado |

**Requisitos não funcionais já atendidos (parcial):** senhas armazenadas com criptografia (hash do Django), proteção CSRF nos formulários e layout responsivo com Bootstrap (RNF01 e RNF02). Conformidade total com a LGPD (RNF04) ainda depende do vínculo parental e do tratamento de dados de menores.

**Regras de negócio previstas:** o sistema não realiza movimentações reais (RN01); menores de idade terão responsável vinculado (RN02); os alertas seguem os limites definidos pelo usuário (RN03); o sistema é educativo e não substitui consultoria financeira (RN04).

### Código-base herdado

O repositório foi iniciado a partir de um projeto didático de **gerenciador de tarefas** em Django. Esse código (app `tarefas`: tarefas, categorias de tarefas e lista com busca) **continua no repositório** e funciona, mas **não faz parte das funcionalidades do Meu Saldo**; ele serve de base e será substituído ou adaptado conforme o desenvolvimento avançar.

## Tecnologias utilizadas

### Em uso hoje

| Tecnologia | Uso |
|---|---|
| [Python](https://www.python.org/) 3.12 ou superior | Linguagem do back-end |
| [Django](https://www.djangoproject.com/) 6.1 | Framework web (autenticação, formulários, templates, admin) |
| [python-dotenv](https://pypi.org/project/python-dotenv/) | Leitura das variáveis do arquivo `.env` |
| SQLite | Banco de dados (já incluso no Python) |
| HTML + Django Templates | Páginas |
| [Bootstrap](https://getbootstrap.com/) 5.3 e Bootstrap Icons (via CDN) | Layout responsivo e ícones |
| CSS e JavaScript | Estilo próprio e pequenas interações |
| Git e GitHub | Controle de versão |

As dependências Python estão em [`requirements.txt`](requirements.txt).

### Previstas na documentação

A documentação de planejamento descreve uma arquitetura cliente-servidor com front-end em HTML5, CSS3 (Tailwind) e JavaScript (React), back-end em Node.js com Express, API REST e banco de dados relacional. **Essa arquitetura ainda não foi adotada no código atual**, que usa Django conforme a tabela acima.

## Pré-requisitos

- **Python 3.12 ou superior** (confira com `python --version`; no Linux/Mac pode ser `python3 --version`).
- **pip** (vem junto com o Python).
- **Git**, para clonar o repositório.
- **Internet** ao abrir o sistema: o Bootstrap é carregado por CDN. Sem internet o sistema funciona, mas sem o visual.

## Instalação e execução

### 1. Clonar o repositório

```bash
git clone https://github.com/galaxydoido/Projeto-Django-gerenciamento-de-tarefas.git
cd Projeto-Django-gerenciamento-de-tarefas
```

### 2. Criar e ativar o ambiente virtual

**Windows (PowerShell ou CMD):**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Quando ativo, o terminal mostra `(.venv)` no início da linha.

> No PowerShell, se aparecer erro de "execução de scripts desabilitada", rode uma vez:
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` e ative de novo.

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar o arquivo `.env` (obrigatório)

O projeto **não inicia sem a variável `SECRET_KEY`**. O arquivo `.env` não vem no repositório (é secreto), então crie o seu a partir do modelo `.env.example`, que fica na **raiz do projeto**, ao lado do `manage.py`:

**Windows:**

```bash
copy .env.example .env
```

**Linux / macOS:**

```bash
cp .env.example .env
```

Para desenvolvimento, **o valor de exemplo já funciona**. Se quiser gerar uma chave própria:

```bash
python -c "from django.core.management.utils import get_random_secret_key as g; print(g())"
```

e cole o resultado em `SECRET_KEY=` dentro do `.env`.

| Variável | Obrigatória | Descrição |
|---|---|---|
| `SECRET_KEY` | Sim | Chave secreta do Django. Sem ela o projeto não inicia. |
| `DEBUG` | Não | `True` (padrão) para desenvolvimento; `False` em produção. |

### 5. Criar o banco de dados

```bash
python manage.py migrate
```

Cria o arquivo `db.sqlite3` e as tabelas.

### 6. (Opcional) Criar um administrador

```bash
python manage.py createsuperuser
```

Necessário apenas para entrar em `/admin/`.

### 7. Iniciar o servidor

```bash
python manage.py runserver
```

Abra no navegador: **http://127.0.0.1:8000/**

### 8. Primeiro uso

1. Você será levado à tela de login. Clique em **Cadastre-se** e crie sua conta (a senha precisa ter pelo menos 8 caracteres, não pode ser só números nem muito comum).
2. Entre com o **e-mail** e a senha cadastrados.
3. Após o login você cai na página inicial do sistema. Por enquanto ela exibe as telas do código-base herdado (lista de tarefas); as telas do Meu Saldo (dashboard, transações, metas...) ainda estão em desenvolvimento.

Para parar o servidor, use `Ctrl + C` no terminal.

## Testes automatizados

```bash
python manage.py test
```

Cobrem cadastro (senha fraca, senhas diferentes, e-mail duplicado, senha criptografada), login/logout, bloqueio de redirecionamento externo no login e o código-base de tarefas.

## Rotas disponíveis

| URL | Descrição | Exige login |
|---|---|---|
| `/usuarios/login/` | Login | Não |
| `/usuarios/cadastro/` | Criar conta | Não |
| `/usuarios/logout/` | Sair (somente POST) | Sim |
| `/admin/` | Administração do Django | Superusuário |
| `/`, `/nova/`, `/<id>/editar/`, `/categorias/` e demais | Telas do código-base de tarefas (não fazem parte do Meu Saldo) | Sim |

## Estrutura do projeto

```text
.
├── manage.py              # Comandos do Django (runserver, migrate, test...)
├── requirements.txt       # Dependências Python
├── .env.example           # Modelo das variáveis de ambiente (copie para .env)
├── setup/                 # Configuração do projeto (settings.py, urls.py, wsgi/asgi)
├── usuarios/              # Cadastro, login e logout (RF01 e RF02)
├── tarefas/               # Código-base herdado (gerenciador de tarefas)
├── templates/             # Páginas HTML (base.html, usuarios/, tarefas/)
└── static/                # CSS, JavaScript e imagens
```

## Problemas comuns

| Mensagem / sintoma | Causa e solução |
|---|---|
| `ImproperlyConfigured: Defina SECRET_KEY no arquivo .env` | O `.env` não existe ou está fora da raiz. Refaça o passo 4. |
| `ModuleNotFoundError: No module named 'django'` (ou `dotenv`) | Ambiente virtual inativo ou dependências não instaladas. Refaça os passos 2 e 3. |
| `No matching distribution found for Django==6.1` | Python antigo. Instale o Python 3.12 ou superior. |
| `'python' não é reconhecido` / `command not found` | Tente `py` (Windows) ou `python3` (Linux/Mac). |
| Página sem estilo, ícones quebrados | Sem internet (Bootstrap vem de CDN). |
| `Error: That port is already in use` | Rode em outra porta: `python manage.py runserver 8080`. |

## Próximos passos

Além das funcionalidades RF03 a RF12 da tabela acima, a documentação prevê como trabalhos futuros:

- **Gamificação:** missões, conquistas e medalhas virtuais para incentivar o cumprimento das metas;
- **Quizzes** ao final de cada conteúdo educativo, com pontuação fictícia;
- **Aplicativo nativo** (Android e iOS), com notificações push em tempo real para os alertas de gastos.

## Equipe

| Integrante | Papel |
|---|---|
| Kellyane Pereira da Silva | Desenvolvimento |
| João Ricardo Dantas Mendes | Desenvolvimento |

**Disciplina:** Projeto de Desenvolvimento de Software — **Professora:** Camila Taumaturgo. Raquel Lopes
