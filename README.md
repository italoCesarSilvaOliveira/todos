# Meu Projeto Django

Descrição: Esse projeto tem o intuito de me proporcionar um aprendizado mais aprofundado de backend utilizando o django.

## Tecnologias utilizadas
- Python (versão 3.13.3)
- Django (versão 5.2.4)
- SQLite
- Python Pacotes:
  - python-decouple
  - dj-database-url
  - django-crispy-forms
  - crispy-bootstrap5


## Instalação e uso

1. Clone o repositório:
    - Crie e ative um virtualenv:
      `python -m venv venv`
    - Entre no seu ambiente virtual (Windows): `.\.venv\Scripts\activate`  

2. Instale dependências:
    - `pip install django==5.2.4 python-decouple dj-database-url django-crispy-forms crispy-bootstrap5`

3. Configuração do arquivo .env

- O projeto utiliza variáveis de ambiente para armazenar informações sensíveis. Crie um arquivo chamado **.env** na raiz do projeto e adicione as variáveis abaixo:

    ```env
    # Gere uma SECRET_KEY nova (veja instruções abaixo)
    SECRET_KEY=sua-secret-key-aqui
    
    # Ativa/desativa o modo debug
    DEBUG=True
    
    # Hosts permitidos (use * apenas em desenvolvimento)
    ALLOWED_HOST=*
    ```
- Como gerar a SECRET_KEY: `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"` 

4. Rode migrações:
    - `python manage.py migrate`

5. Execute o servidor:
    - `python manage.py runserver`
