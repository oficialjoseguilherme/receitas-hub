# Livro de Receitas - Grupo 33

Receitas-Hub é uma API que possibilita a criação de uma **comunidade com o fim de compartilhar receitas culinárias**. Esta API permite cadastrar, consultar, editar e remover receitas, filtrá-las por dificuldade e tempo de preparo, e "curtir" as receitas favoritas. Cada receita guarda ingredientes, modo de preparo, porções e se é vegetariana.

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

## Endpoints

| Verbo  | Rota                          | Descrição                                   | Status                |
|--------|-------------------------------|---------------------------------------------|-----------------------|
| GET    | `/api/receitas/`              | Lista receitas (aceita filtros)             | 200                   |
| POST   | `/api/receitas/`              | Cria uma receita                            | 201, 400              |
| GET    | `/api/receitas/{id}/`         | Detalha uma receita                         | 200, 404              |
| PUT    | `/api/receitas/{id}/`         | Atualiza todos os campos                    | 200, 400, 404         |
| PATCH  | `/api/receitas/{id}/`         | Atualiza campos parcialmente                | 200, 400, 404         |
| DELETE | `/api/receitas/{id}/`         | Remove uma receita                          | 204, 404              |
| POST   | `/api/receitas/{id}/curtir/`  | Soma 1 em `curtidas`                        | 200, 404              |

**Filtros (GET lista):** `?dificuldade=FACIL|MEDIA|DIFICIL` e `?tempo_max=<minutos>` \
Exemplo: `/api/receitas/?dificuldade=facil&tempo_max=30`

**Validações:** `tempo_preparo_min` deve ser maior que 0; `porcoes` deve estar entre 1 e 50.

## Exemplos de requisição e resposta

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