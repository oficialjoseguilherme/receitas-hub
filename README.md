# Livro de Receitas - Grupo 33

Um grupo de entusiastas gastronômicos estavam a procura de um meio organizado e eficiente para compartilhar receitas culinárias, então contrataram desenvolvedores para criar um sistema que atendesse esta demanda. **Receitas-Hub** é uma API que soluciona esta situação ao possibilitar cadastrar, consultar, editar e remover receitas, assim como filtrá-las por dificuldade e tempo de preparo, e "curtir" as receitas favoritas. Cada receita guarda ingredientes, modo de preparo, porções e se é vegetariana.

## Requisitos e instalação

- `Python 3.14+`
- `Git`

Para instalar Receitas-Hub, execute:

```bash 
# Criar uma cópia local do repositório
git clone https://github.com/oficialjoseguilherme/receitas-hub.git

# Mudar para o diretório do projeto
cd receitas-hub

# Cria um ambiente virtual
python -m venv venv  

# Ativar o ambiente virtual
source venv/bin/activate      # Linux
venv\Scripts\activate         # Windows

# Instalar os requerimentos do projeto
pip install -r requirements.txt

# Criar as tabelas do banco de dados
python manage.py migrate
```

## Execução

```bash
# Iniciar o servidor de desenvolvimento
python manage.py runserver
```
A API ficará disponível em `http://127.0.0.1:8000/api/receitas/`.
Para parar o servidor, pressione `Ctrl+C`.

## Diagrama ER

![diagrama_er](/docs/Modelos_de_dados.drawio.png)

## View Diagram

![view_diagram](/docs/dbeaver_diagrama.jpeg)

## Endpoints

### Receitas (recurso principal)

| Verbo  | Rota                         | Descrição                                                                 | Status             |
|--------|------------------------------|---------------------------------------------------------------------------|--------------------|
| GET    | `/api/receitas/`             | Lista receitas. Filtros: `categoria`, `autor`, `ingrediente` (ids), `dificuldade` (`facil`, `media`, `dificil`), `tempo_max` (minutos) | 200, 400 |
| POST   | `/api/receitas/`             | Cria uma receita com `autor`, `categoria` e `ingredientes` (por id)       | 201, 400           |
| GET    | `/api/receitas/{id}/`        | Detalha uma receita                                                       | 200, 404           |
| PUT    | `/api/receitas/{id}/`        | Atualiza todos os campos (a lista `ingredientes` é substituída por inteiro) | 200, 400, 404    |
| PATCH  | `/api/receitas/{id}/`        | Atualiza parcialmente (se enviar `ingredientes`, a lista é substituída por inteiro) | 200, 400, 404 |
| DELETE | `/api/receitas/{id}/`        | Remove a receita e os itens de ingredientes dela                          | 204, 404           |
| POST   | `/api/receitas/{id}/curtir/` | Soma 1 em `curtidas` (não aceita corpo na requisição)                     | 200, 400, 404      |


### Categorias

| Verbo  | Rota                    | Descrição                                          | Status        |
|--------|-------------------------|----------------------------------------------------|---------------|
| GET    | `/api/categorias/`      | Lista categorias                                   | 200           |
| POST   | `/api/categorias/`      | Cria uma categoria                                 | 201, 400      |
| GET    | `/api/categorias/{id}/` | Detalha uma categoria                              | 200, 404      |
| PUT    | `/api/categorias/{id}/` | Atualiza todos os campos                           | 200, 400, 404 |
| PATCH  | `/api/categorias/{id}/` | Atualiza campos parcialmente                       | 200, 400, 404 |
| DELETE | `/api/categorias/{id}/` | Remove uma categoria (409 se houver receitas nela) | 204, 404, 409 |

### Autores

| Verbo  | Rota                 | Descrição                                     | Status        |
|--------|----------------------|-----------------------------------------------|---------------|
| GET    | `/api/autores/`      | Lista autores                                 | 200           |
| POST   | `/api/autores/`      | Cria um autor                                 | 201, 400      |
| GET    | `/api/autores/{id}/` | Detalha um autor                              | 200, 404      |
| PUT    | `/api/autores/{id}/` | Atualiza todos os campos                      | 200, 400, 404 |
| PATCH  | `/api/autores/{id}/` | Atualiza campos parcialmente                  | 200, 400, 404 |
| DELETE | `/api/autores/{id}/` | Remove um autor (409 se houver receitas dele) | 204, 404, 409 |

### Ingredientes

| Verbo  | Rota                      | Descrição                                     | Status        |
|--------|---------------------------|-----------------------------------------------|---------------|
| GET    | `/api/ingredientes/`      | Lista ingredientes                            | 200           |
| POST   | `/api/ingredientes/`      | Cria um ingrediente                           | 201, 400      |
| GET    | `/api/ingredientes/{id}/` | Detalha um ingrediente                        | 200, 404      |
| PUT    | `/api/ingredientes/{id}/` | Atualiza todos os campos                      | 200, 400, 404 |
| PATCH  | `/api/ingredientes/{id}/` | Atualiza campos parcialmente                  | 200, 400, 404 |
| DELETE | `/api/ingredientes/{id}/` | Remove um ingrediente (409 se estiver em uso) | 204, 404, 409 |

**Filtros (GET lista):** `?dificuldade=FACIL|MEDIA|DIFICIL` e `?tempo_max=<minutos>` \
Exemplo: `/api/receitas/?dificuldade=facil&tempo_max=30`

**Validações:** `tempo_preparo_min` deve ser maior que 0; `porcoes` deve estar entre 1 e 50.

## Exemplos de requisição e resposta

### POST `/api/receitas/`: criar

**Requisição**
```bash
curl -X POST http://127.0.0.1:8000/api/receitas/ \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Bolo de cenoura", "ingredientes": "cenoura, ovos, farinha", "modo_preparo": "Bata e asse.", "tempo_preparo_min": 60, "porcoes": 8, "dificuldade": "FACIL"}'
```

**Resposta (201 Created)**
```json
{
  "id": 1,
  "titulo": "Bolo de cenoura",
  "ingredientes": "cenoura, ovos, farinha",
  "modo_preparo": "Bata e asse.",
  "tempo_preparo_min": 60,
  "porcoes": 8,
  "dificuldade": "FACIL",
  "curtidas": 0,
  "criado_em": "2026-12-04T09:51:43.469974-03:00",
  "eh_vegetariano": false
}
```

### GET `/api/receitas/`: listar

**Requisição**
```bash
curl http://127.0.0.1:8000/api/receitas/
```

**Resposta (200 OK)**
```json
[
  {
    "id": 1,
    "titulo": "Bolo de cenoura",
    "ingredientes": "cenoura, ovos, farinha",
    "modo_preparo": "Bata e asse.",
    "tempo_preparo_min": 60,
    "porcoes": 8,
    "dificuldade": "FACIL",
    "curtidas": 0,
    "criado_em": "2026-12-04T09:51:43.469974-03:00",
    "eh_vegetariano": false
  }
]
```

### GET `/api/receitas/?dificuldade=facil&tempo_max=60`: listar com filtros

**Requisição**
```bash
curl "http://127.0.0.1:8000/api/receitas/?dificuldade=facil&tempo_max=60"
```

**Resposta (200 OK)**
```json
[
  {
    "id": 1,
    "titulo": "Bolo de cenoura",
    "ingredientes": "cenoura, ovos, farinha",
    "modo_preparo": "Bata e asse.",
    "tempo_preparo_min": 60,
    "porcoes": 8,
    "dificuldade": "FACIL",
    "curtidas": 0,
    "criado_em": "2026-12-04T09:51:43.469974-03:00",
    "eh_vegetariano": false
  }
]
```

### GET `/api/receitas/{id}/`: detalhar

**Requisição**
```bash
curl http://127.0.0.1:8000/api/receitas/1/
```

**Resposta (200 OK)**
```json
{
  "id": 1,
  "titulo": "Bolo de cenoura",
  "ingredientes": "cenoura, ovos, farinha",
  "modo_preparo": "Bata e asse.",
  "tempo_preparo_min": 60,
  "porcoes": 8,
  "dificuldade": "FACIL",
  "curtidas": 0,
  "criado_em": "2026-12-04T09:51:43.469974-03:00",
  "eh_vegetariano": false
}
```

### PUT `/api/receitas/{id}/`: atualizar todos os campos

**Requisição**
```bash
curl -X PUT http://127.0.0.1:8000/api/receitas/1/ \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Bolo de cenoura com cobertura", "ingredientes": "cenoura, ovos, farinha, chocolate", "modo_preparo": "Bata, asse e cubra.", "tempo_preparo_min": 70, "porcoes": 10, "dificuldade": "MEDIA", "eh_vegetariano": true}'
```

**Resposta (200 OK)**
```json
{
  "id": 1,
  "titulo": "Bolo de cenoura com cobertura",
  "ingredientes": "cenoura, ovos, farinha, chocolate",
  "modo_preparo": "Bata, asse e cubra.",
  "tempo_preparo_min": 70,
  "porcoes": 10,
  "dificuldade": "MEDIA",
  "curtidas": 0,
  "criado_em": "2026-12-04T09:51:43.469974-03:00",
  "eh_vegetariano": true
}
```

### PATCH `/api/receitas/{id}/`: atualizar parcialmente

**Requisição**
```bash
curl -X PATCH http://127.0.0.1:8000/api/receitas/1/ \
  -H "Content-Type: application/json" \
  -d '{"porcoes": 12}'
```

**Resposta (200 OK)**
```json
{
  "id": 1,
  "titulo": "Bolo de cenoura com cobertura",
  "ingredientes": "cenoura, ovos, farinha, chocolate",
  "modo_preparo": "Bata, asse e cubra.",
  "tempo_preparo_min": 70,
  "porcoes": 12,
  "dificuldade": "MEDIA",
  "curtidas": 0,
  "criado_em": "2026-12-04T09:51:43.469974-03:00",
  "eh_vegetariano": true
}
```

### POST `/api/receitas/{id}/curtir/`: curtir

A requisição **não deve ter corpo**. Cada chamada soma 1 em `curtidas`.

**Requisição**
```bash
curl -X POST http://127.0.0.1:8000/api/receitas/1/curtir/
```

**Resposta (200 OK)**
```json
{
  "id": 1,
  "curtidas": 1
}
```

### GET `/api/receitas/resumo/`: resumo

**Requisição**
```bash
curl http://127.0.0.1:8000/api/receitas/resumo/
```

**Resposta (200 OK)**
```json
{
  "total_receitas": 1,
  "total_curtidas": 1,
  "receitas_faceis": 0,
  "receitas_medias": 1,
  "receitas_dificeis": 0
}
```

### DELETE `/api/receitas/{id}/`: remover

**Requisição**
```bash
curl -X DELETE http://127.0.0.1:8000/api/receitas/1/
```

**Resposta (204 No Content):** sem corpo.

## Exemplos de erro

### 400: validação dos campos (POST, PUT e PATCH)

**Requisição**
```bash
curl -X POST http://127.0.0.1:8000/api/receitas/ \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Teste", "ingredientes": "x", "modo_preparo": "x", "tempo_preparo_min": 0, "porcoes": 100}'
```

**Resposta (400 Bad Request)**
```json
{
  "tempo_preparo_min": ["O tempo de preparo deve ser maior que zero."],
  "porcoes": ["A quantidade de porções deve estar entre 1 e 50."]
}
```

### 400: filtro inválido (GET `/api/receitas/`)

**Requisição:** `GET /api/receitas/?dificuldade=xyz`

**Resposta (400 Bad Request)**
```json
{
  "dificuldade": "Informe facil, media ou dificil."
}
```

**Requisição:** `GET /api/receitas/?tempo_max=abc`

**Resposta (400 Bad Request)**
```json
{
  "tempo_max": "Informe um número inteiro."
}
```

### 400: curtir com corpo

**Requisição**
```bash
curl -X POST http://127.0.0.1:8000/api/receitas/1/curtir/ \
  -H "Content-Type: application/json" \
  -d '{"curtidas": 99}'
```

**Resposta (400 Bad Request)**
```json
{
  "detail": "A ação de curtir não aceita dados. Cada solicitação adiciona apenas uma curtida."
}
```

### 404: receita inexistente

**Requisição:** `GET /api/receitas/99999/`

**Resposta (404 Not Found)**
```json
{
  "detail": "No Receita matches the given query."
}
```


## Coleção de Testes
### Teste do verbo GET /api/receitas/
![teste_get](testes/teste_get.jpeg)

### Teste do verbo POST /api/receitas/
![teste_post](testes/teste_post.jpeg)

### Teste do verbo GET /api/receitas/<id>/
![teste_get_id](testes/teste_get_id.jpeg)

### Teste do verbo PUT /api/receitas/<id>/
![teste_put](testes/teste_put.jpeg)

### Teste do verbo PATCH /api/receitas/<id>/
![teste_patch](testes/teste_patch.jpeg)

### Teste do verbo DELETE /api/receitas/<id>/
![teste_delete](testes/teste_delete.jpeg)

## Teste do POST /api/receitas/<id>/curtir/
![teste_post_curtir](testes/teste_post_curtir.jpeg)

## Integrantes

- Gabriel Luis Dantas Matos
- Júlio César Silva Oliveira
- Jardison Ferreira Rocha
- José Guilherme Magalhães De Almeida
- João Marcos Sousa Almeida