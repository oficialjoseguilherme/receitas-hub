# Livro de Receitas - Grupo 33

Um grupo de entusiastas gastronômicos estavam a procura de um meio organizado e eficiente para compartilhar receitas culinárias, então contrataram desenvolvedores para criar um sistema que atendesse esta demanda. **Receitas-Hub** é uma API que soluciona esta situação ao possibilitar cadastrar, consultar, editar e remover receitas, assim como filtrá-las por dificuldade e tempo de preparo, e "curtir" as receitas favoritas. Cada receita pertence a um autor e a uma categoria, e guarda os ingredientes cadastrados (com quantidade e unidade em cada receita), modo de preparo, porções e se é vegetariana.

## Requisitos e instalação

- `Python 3.14+`
- `Git`
- `Docker` com Docker Compose

Para instalar Receitas-Hub, execute:

```bash 
# Criar uma cópia local do repositório
git clone https://github.com/oficialjoseguilherme/receitas-hub.git

# Mudar para o diretório do projeto
cd receitas-hub

cp .env.example .env
docker compose up -d
docker compose ps               # aguardar "healthy"


# Cria um ambiente virtual
python -m venv venv  

# Ativar o ambiente virtual
source venv/bin/activate      # Linux
venv\Scripts\activate         # ou Windows

# Instalar os requerimentos do projeto
pip install -r requirements.txt

# Criar as tabelas do banco de dados
python manage.py migrate
python manage.py createsuperuser
```

### Configurando .env
altere .env com base no .env.example e crie seu usuário e senha pro banco MYSQL

### Execução
python manage.py runserver

A API ficará disponível em `http://127.0.0.1:8000/api/receitas/` e o admin em `http://127.0.0.1:8000/admin/`.
Para parar o servidor, pressione `Ctrl+C`.

### Observações sobre versões

- **MySQL 8.4:** o `docker-compose.yml` usa `mysql:8.4` (e não 8.0) porque o Django 6.1 exige MySQL 8.4 ou superior; com o 8.0 o `runserver` e o `migrate` falham com `MySQL 8.4 or later is required`.


## Diagrama ER

![diagrama_er](/docs/Modelos_de_dados.drawio.png)

## View Diagram

![view_diagram](/docs/dbeaver_diagrama.jpeg)

## Entidades

### Receita (recurso principal)

| Campo | Tipo | Restrições |
|---|---|---|
| `id` | BigAutoField | PK |
| `titulo` | CharField(128) | obrigatório |
| `modo_preparo` | TextField | obrigatório |
| `tempo_preparo_min` | PositiveSmallIntegerField | obrigatório, maior que 0 |
| `porcoes` | PositiveSmallIntegerField | obrigatório, entre 1 e 50 |
| `dificuldade` | CharField(16) | opções: `FACIL`, `MEDIA`, `DIFICIL`; padrão `FACIL` |
| `curtidas` | PositiveBigIntegerField | padrão `0`, somado pela ação `/curtir/` |
| `criado_em` | DateTimeField | preenchido automaticamente (`auto_now_add`), somente leitura na API |
| `eh_vegetariano` | BooleanField | padrão `False` |
| `autor` | ForeignKey → Autor | opcional (`null=True`) |
| `categoria` | ForeignKey → Categoria | opcional (`null=True`) |
| `ingredientes` | ManyToManyField → Ingrediente | `through=Ingrediente_Receita` (não cria coluna na tabela) |

Ordenação: `-criado_em`, `titulo` (mais recentes primeiro).

### Autor

| Campo | Tipo | Restrições |
|---|---|---|
| `id` | BigAutoField | PK |
| `nome` | CharField(120) | obrigatório |
| `email` | EmailField | **único** |
| `biografia` | TextField | opcional |
| `data_cadastro` | DateTimeField | preenchido automaticamente (`auto_now_add`), somente leitura na API |

Ordenação: `-data_cadastro` (mais recentes primeiro).

### Categoria

| Campo | Tipo | Restrições |
|---|---|---|
| `id` | BigAutoField | PK |
| `nome` | CharField(60) | **único** |
| `descricao` | TextField | obrigatório |
| `ativa` | BooleanField | padrão `False` |
| `ordem_exibicao` | PositiveIntegerField | obrigatório |

Ordenação: `ordem_exibicao`, `nome`.

### Ingrediente

| Campo | Tipo | Restrições |
|---|---|---|
| `id` | BigAutoField | PK |
| `nome` | CharField(80) | **único** |
| `unidade_padrao` | CharField(32) | opções: `GRAMA`, `MILILITRO`, `UNIDADE`, `XICARA`, `COLHER`; padrão `GRAMA` |
| `calorias_por_100g` | DecimalField(6,1) | opcional (`null`) |
| `eh_alergenico` | BooleanField | padrão `False` |

Ordenação: `nome`.

### Ingrediente_Receita (tabela intermediária do N:N)

| Campo | Tipo | Restrições |
|---|---|---|
| `id` | BigAutoField | PK |
| `receita` | ForeignKey → Receita | obrigatório |
| `ingrediente` | ForeignKey → Ingrediente | obrigatório |
| `quantidade` | DecimalField(8,2) | mínimo 0,01 |
| `unidade` | CharField(32) | mesmas opções de `unidade_padrao` |

Restrição: `UniqueConstraint(receita, ingrediente)`, que impede o mesmo ingrediente duas vezes na mesma receita.
Ordenação: `receita`, `ingrediente`.

## Relacionamentos e `on_delete`

| Relação | Tipo | on_delete | related_name | Motivo |
|---|---|---|---|---|
| Receita → Autor | 1:N | `PROTECT` | `receitas` | Não apagar um autor que tem receitas publicadas. A API devolve 409. |
| Receita → Categoria | 1:N | `PROTECT` | `receitas` | Não deixar receitas sem categoria por acidente. A API devolve 409. |
| Ingrediente_Receita → Receita | 1:N | `CASCADE` | `itens` | Os itens só existem dentro da receita. Ao apagá-la, a lista de ingredientes some junto. |
| Ingrediente_Receita → Ingrediente | 1:N | `PROTECT` | `usos` | Um ingrediente usado em alguma receita não pode ser apagado. A API devolve 409. |
| Receita ↔ Ingrediente | N:N | (via tabela acima) | `receitas` | A tabela intermediária guarda `quantidade` e `unidade`, que pertencem à relação e não a um dos lados. |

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
| GET    | `/api/receitas/resumo/`      | Resumo com totais de receitas, curtidas, receitas por dificuldade e por categoria        | 200                |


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

### Novas entidades

Os exemplos de receita mais abaixo supõem que existem a categoria de `id` 1, o autor de `id` 1 e os ingredientes Cenoura (`id` 1), Ovo (`id` 2) e Farinha de trigo (`id` 3).

#### POST `/api/categorias/`: criar categoria

**Requisição**
```bash
curl -X POST http://127.0.0.1:8000/api/categorias/ \
  -H "Content-Type: application/json" \
  -d '{"nome": "Sobremesas", "descricao": "Doces, bolos e tortas.", "ativa": true, "ordem_exibicao": 1}'
```

**Resposta (201 Created)**
```json
{
  "id": 1,
  "nome": "Sobremesas",
  "descricao": "Doces, bolos e tortas.",
  "ativa": true,
  "ordem_exibicao": 1
}
```

#### POST `/api/autores/`: criar autor

**Requisição**
```bash
curl -X POST http://127.0.0.1:8000/api/autores/ \
  -H "Content-Type: application/json" \
  -d '{"nome": "Maria Silva", "email": "maria@exemplo.com", "biografia": "Confeiteira e autora de livros de receitas."}'
```

**Resposta (201 Created)**
```json
{
  "id": 1,
  "nome": "Maria Silva",
  "email": "maria@exemplo.com",
  "biografia": "Confeiteira e autora de livros de receitas.",
  "data_cadastro": "2026-12-14T20:30:15.318204-03:00"
}
```

#### POST `/api/ingredientes/`: criar ingrediente

**Requisição**
```bash
curl -X POST http://127.0.0.1:8000/api/ingredientes/ \
  -H "Content-Type: application/json" \
  -d '{"nome": "Cenoura", "unidade_padrao": "GRAMA", "calorias_por_100g": 41.0, "eh_alergenico": false}'
```

**Resposta (201 Created)**
```json
{
  "id": 1,
  "nome": "Cenoura",
  "unidade_padrao": "GRAMA",
  "calorias_por_100g": "41.0",
  "eh_alergenico": false
}
```

### Receitas

O `autor` e a `categoria` são enviados pelo `id`. Cada item de `ingredientes` informa o `id` do ingrediente, a `quantidade` e a `unidade`.

#### POST `/api/receitas/`: criar

**Requisição**
```bash
curl -X POST http://127.0.0.1:8000/api/receitas/ \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Bolo de cenoura",
    "autor": 1,
    "categoria": 1,
    "ingredientes": [
      {"ingrediente": 1, "quantidade": 300, "unidade": "GRAMA"},
      {"ingrediente": 2, "quantidade": 3, "unidade": "UNIDADE"},
      {"ingrediente": 3, "quantidade": 250, "unidade": "GRAMA"}
    ],
    "modo_preparo": "Bata e asse.",
    "tempo_preparo_min": 60,
    "porcoes": 8,
    "dificuldade": "FACIL"
  }'
```

**Resposta (201 Created)**
```json
{
  "id": 1,
  "autor": 1,
  "categoria": 1,
  "titulo": "Bolo de cenoura",
  "ingredientes": [
    {"ingrediente": 1, "quantidade": "300.00", "unidade": "GRAMA"},
    {"ingrediente": 2, "quantidade": "3.00", "unidade": "UNIDADE"},
    {"ingrediente": 3, "quantidade": "250.00", "unidade": "GRAMA"}
  ],
  "modo_preparo": "Bata e asse.",
  "tempo_preparo_min": 60,
  "porcoes": 8,
  "dificuldade": "FACIL",
  "curtidas": 0,
  "criado_em": "2026-12-14T20:41:12.514233-03:00",
  "eh_vegetariano": false
}
```

#### GET `/api/receitas/`: listar

**Requisição**
```bash
curl http://127.0.0.1:8000/api/receitas/
```

**Resposta (200 OK)**
```json
[
  {
    "id": 1,
    "autor": 1,
    "categoria": 1,
    "titulo": "Bolo de cenoura",
    "ingredientes": [
      {"ingrediente": 1, "quantidade": "300.00", "unidade": "GRAMA"},
      {"ingrediente": 2, "quantidade": "3.00", "unidade": "UNIDADE"},
      {"ingrediente": 3, "quantidade": "250.00", "unidade": "GRAMA"}
    ],
    "modo_preparo": "Bata e asse.",
    "tempo_preparo_min": 60,
    "porcoes": 8,
    "dificuldade": "FACIL",
    "curtidas": 0,
    "criado_em": "2026-12-14T20:41:12.514233-03:00",
    "eh_vegetariano": false
  }
]
```

#### GET `/api/receitas/?dificuldade=facil&tempo_max=60`: listar com filtros

Também é possível filtrar por `autor` e por `ingrediente` (por exemplo, `?ingrediente=1`).

**Requisição**
```bash
curl "http://127.0.0.1:8000/api/receitas/?dificuldade=facil&tempo_max=60"
```

**Resposta (200 OK)**
```json
[
  {
    "id": 1,
    "autor": 1,
    "categoria": 1,
    "titulo": "Bolo de cenoura",
    "ingredientes": [
      {"ingrediente": 1, "quantidade": "300.00", "unidade": "GRAMA"},
      {"ingrediente": 2, "quantidade": "3.00", "unidade": "UNIDADE"},
      {"ingrediente": 3, "quantidade": "250.00", "unidade": "GRAMA"}
    ],
    "modo_preparo": "Bata e asse.",
    "tempo_preparo_min": 60,
    "porcoes": 8,
    "dificuldade": "FACIL",
    "curtidas": 0,
    "criado_em": "2026-12-14T20:41:12.514233-03:00",
    "eh_vegetariano": false
  }
]
```

#### GET `/api/receitas/?categoria=1`: listar por categoria

Também aceita `?autor={id}` e `?ingrediente={id}`, que podem ser combinados com `dificuldade` e `tempo_max`.

**Requisição**
```bash
curl "http://127.0.0.1:8000/api/receitas/?categoria=1"
```

**Resposta (200 OK):** lista apenas as receitas da categoria 1, no mesmo formato da listagem acima.

#### GET `/api/receitas/{id}/`: detalhar

**Requisição**
```bash
curl http://127.0.0.1:8000/api/receitas/1/
```

**Resposta (200 OK)**
```json
{
  "id": 1,
  "autor": 1,
  "categoria": 1,
  "titulo": "Bolo de cenoura",
  "ingredientes": [
    {"ingrediente": 1, "quantidade": "300.00", "unidade": "GRAMA"},
    {"ingrediente": 2, "quantidade": "3.00", "unidade": "UNIDADE"},
    {"ingrediente": 3, "quantidade": "250.00", "unidade": "GRAMA"}
  ],
  "modo_preparo": "Bata e asse.",
  "tempo_preparo_min": 60,
  "porcoes": 8,
  "dificuldade": "FACIL",
  "curtidas": 0,
  "criado_em": "2026-12-14T20:41:12.514233-03:00",
  "eh_vegetariano": false
}
```

### PUT `/api/receitas/{id}/`: atualizar todos os campos

**Requisição**
```bash
curl -X PUT http://127.0.0.1:8000/api/receitas/1/ \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Bolo de cenoura com cobertura",
    "autor": 1,
    "categoria": 1,
    "ingredientes": [
      {"ingrediente": 1, "quantidade": 350, "unidade": "GRAMA"},
      {"ingrediente": 2, "quantidade": 4, "unidade": "UNIDADE"},
      {"ingrediente": 3, "quantidade": 250, "unidade": "GRAMA"}
    ],
    "modo_preparo": "Bata, asse e cubra.",
    "tempo_preparo_min": 70,
    "porcoes": 10,
    "dificuldade": "MEDIA",
    "eh_vegetariano": true
  }'
```

**Resposta (200 OK)**
```json
{
  "id": 1,
  "autor": 1,
  "categoria": 1,
  "titulo": "Bolo de cenoura com cobertura",
  "ingredientes": [
    {"ingrediente": 1, "quantidade": "350.00", "unidade": "GRAMA"},
    {"ingrediente": 2, "quantidade": "4.00", "unidade": "UNIDADE"},
    {"ingrediente": 3, "quantidade": "250.00", "unidade": "GRAMA"}
  ],
  "modo_preparo": "Bata, asse e cubra.",
  "tempo_preparo_min": 70,
  "porcoes": 10,
  "dificuldade": "MEDIA",
  "curtidas": 0,
  "criado_em": "2026-12-14T20:41:12.514233-03:00",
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
  "autor": 1,
  "categoria": 1,
  "titulo": "Bolo de cenoura com cobertura",
  "ingredientes": [
    {"ingrediente": 1, "quantidade": "350.00", "unidade": "GRAMA"},
    {"ingrediente": 2, "quantidade": "4.00", "unidade": "UNIDADE"},
    {"ingrediente": 3, "quantidade": "250.00", "unidade": "GRAMA"}
  ],
  "modo_preparo": "Bata, asse e cubra.",
  "tempo_preparo_min": 70,
  "porcoes": 12,
  "dificuldade": "MEDIA",
  "curtidas": 0,
  "criado_em": "2026-12-14T20:41:12.514233-03:00",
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
  "receitas_dificeis": 0,
  "receitas_por_categoria": [
    {"id": 1, "nome": "Sobremesas", "total": 1}
  ]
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
  -d '{"autor": 1, "categoria": 1, "titulo": "Teste", "ingredientes": [{"ingrediente": 1, "quantidade": 100, "unidade": "GRAMA"}], "modo_preparo": "x", "tempo_preparo_min": 0, "porcoes": 100}'
```

**Resposta (400 Bad Request)**
```json
{
  "tempo_preparo_min": ["O tempo de preparo deve ser maior que zero."],
  "porcoes": ["A quantidade de porções deve estar entre 1 e 50."]
}
```

### 400: chave estrangeira inexistente (POST, PUT e PATCH)

**Requisição**
```bash
curl -X POST http://127.0.0.1:8000/api/receitas/ \
  -H "Content-Type: application/json" \
  -d '{"autor": 1, "categoria": 99, "titulo": "Teste", "ingredientes": [{"ingrediente": 1, "quantidade": 100, "unidade": "GRAMA"}], "modo_preparo": "x", "tempo_preparo_min": 10, "porcoes": 2}'
```

**Resposta (400 Bad Request)**
```json
{
  "categoria": ["Pk inválido \"99\" - objeto não existe."]
}
```

O mesmo vale para `autor` e para o `ingrediente` dentro de `ingredientes`.

### 400: categoria ou autor não informados

**Requisição**
```bash
curl -X POST http://127.0.0.1:8000/api/receitas/ \
  -H "Content-Type: application/json" \
  -d '{"autor": 1, "titulo": "Teste", "ingredientes": [{"ingrediente": 1, "quantidade": 100, "unidade": "GRAMA"}], "modo_preparo": "x", "tempo_preparo_min": 10, "porcoes": 2}'
```

**Resposta (400 Bad Request)**
```json
{
  "categoria": ["Este campo é obrigatório."]
}
```

### 400: ingrediente repetido na mesma receita

**Requisição**
```bash
curl -X POST http://127.0.0.1:8000/api/receitas/ \
  -H "Content-Type: application/json" \
  -d '{"autor": 1, "categoria": 1, "titulo": "Teste", "ingredientes": [{"ingrediente": 1, "quantidade": 100, "unidade": "GRAMA"}, {"ingrediente": 1, "quantidade": 50, "unidade": "GRAMA"}], "modo_preparo": "x", "tempo_preparo_min": 10, "porcoes": 2}'
```

**Resposta (400 Bad Request)**
```json
{
  "ingredientes": ["Não é permitido repetir ingredientes na mesma receita."]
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

**Requisição:** `GET /api/receitas/?categoria=abc`

**Resposta (400 Bad Request)**
```json
{
  "categoria": "Informe um ID inteiro."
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


### 409: apagar registro em uso (categoria, autor ou ingrediente)

As três relações usam `on_delete=PROTECT`. Se a categoria, o autor ou o ingrediente estiver vinculado a alguma receita, a API recusa a exclusão em vez de devolver erro 500.

**Requisição**
```bash
curl -X DELETE http://127.0.0.1:8000/api/categorias/1/
```

**Resposta (409 Conflict)**
```json
{
  "detail": "Não é possível excluir este registro, pois ele está vinculado a uma receita."
}
```

A mesma resposta vale para `DELETE /api/autores/{id}/` e `DELETE /api/ingredientes/{id}/`.

## Coleção de Testes - Receita
### Teste do verbo GET /api/receitas/
![teste_get](testes/teste_get.jpeg)

### Teste do verbo POST /api/receitas/
![teste_post](testes/teste_post.jpeg)

### Teste do verbo GET /api/receitas/&lt;id&gt;/
![teste_get_id](testes/teste_get_id.jpeg)

### Teste do verbo PUT /api/receitas/&lt;id&gt;/
![teste_put](testes/teste_put.jpeg)

### Teste do verbo PATCH /api/receitas/&lt;id&gt;/
![teste_patch](testes/teste_patch.jpeg)

### Teste do verbo DELETE /api/receitas/&lt;id&gt;/
![teste_delete](testes/teste_delete.jpeg)

### Teste do verbo POST /api/receitas/&lt;id&gt;/curtir/
![teste_post_curtir](testes/teste_post_curtir.jpeg)

## Coleção de Testes - Autor
### Teste do verbo GET /api/autores/
![teste_get](testes-autor/teste_get_autor.jpeg)

### Teste do verbo POST /api/autores/
![teste_post](testes-autor/teste_post_autor.jpeg)

### Teste do verbo GET /api/autores/&lt;id&gt;/
![teste_get_id](testes-autor/teste_get_id_autor.jpeg)

### Teste do verbo PUT /api/autores/&lt;id&gt;/
![teste_put](testes-autor/teste_put_autor.jpeg)

### Teste do verbo PATCH /api/autores/&lt;id&gt;/
![teste_patch](testes-autor/teste_patch_autor.jpeg)

### Teste do verbo DELETE /api/autores/&lt;id&gt;/
![teste_delete](testes-autor/teste_delete_autor.jpeg)

## Coleção de Testes - Categoria
### Teste do verbo GET /api/categorias/
![teste_get](testes-categoria/teste_get_categoria.jpeg)

### Teste do verbo POST /api/categorias/
![teste_post](testes-categoria/teste_post_categoria.jpeg)

### Teste do verbo GET /api/categorias/&lt;id&gt;/
![teste_get_id](testes-categoria/teste_get_id_categoria.jpeg)

### Teste do verbo PUT /api/categorias/&lt;id&gt;/
![teste_put](testes-categoria/teste_put_categoria.jpeg)

### Teste do verbo PATCH /api/categorias/&lt;id&gt;/
![teste_patch](testes-categoria/teste_patch_categoria.jpeg)

### Teste do verbo DELETE /api/categorias/&lt;id&gt;/
![teste_delete](testes-categoria/teste_delete_categoria.jpeg)

## Coleção de Testes - Ingrediente
### Teste do verbo GET /api/ingredientes/
![teste_get](testes-ingredientes/teste_get_ingrediente.jpeg)

### Teste do verbo POST /api/ingredientes/
![teste_post](testes-ingredientes/teste_post_ingrediente.jpeg)

### Teste do verbo GET /api/ingredientes/&lt;id&gt;/
![teste_get_id](testes-ingredientes/teste_get_id_ingrediente.jpeg)

### Teste do verbo PUT /api/ingredientes/&lt;id&gt;/
![teste_put](testes-ingredientes/teste_put_ingredientes.jpeg)

### Teste do verbo PATCH /api/ingredientes/&lt;id&gt;/
![teste_patch](testes-ingredientes/teste_patch_ingredientes.jpeg)

### Teste do verbo DELETE /api/ingredientes/&lt;id&gt;/
![teste_delete](testes-ingredientes/teste_delete_ingrediente.jpeg)


## Integrantes

- Gabriel Luis Dantas Matos
- Júlio César Silva Oliveira
- Jardison Ferreira Rocha
- José Guilherme Magalhães De Almeida
- João Marcos Sousa Almeida