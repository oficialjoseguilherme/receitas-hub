# Livro de Receitas - Grupo 33

Receitas-Hub é uma API que possibilita a criação de uma **comunidade com o fim de compartillhar receitas culinárias**.

Uma comunidade de pessoas que gostam de cozinhar precisa de um lugar para compartilhar receitas. Esta API permite cadastrar, consultar, editar e remover
receitas, filtrá-las por dificuldade e tempo de preparo, e "curtir" as receitas favoritas. Cada receita guarda ingredientes, modo de preparo,
porções e se é vegetariana.

## Requerimentos e instalação

- `Python 3.<X>+`

Para instalar Receitas-Hub, execute:

```bash 
# Criar uma cópia local do repositório
git clone https://github.com/oficialjoseguilherme/receitas-hub.git

# Mudar para o diretório do projeto
cd receitas-hub

# Cria um ambiente virtual
python -m venv venv  

# Ativar o ambiente virtual
source .venv/bin/activate      # Linux
.venv\Scripts\activate         # Windows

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

**Filtros (GET lista):** `?dificuldade=facil|media|dificil` e `?tempo_max=<minutos>`
Exemplo: `/api/receitas/?dificuldade=facil&tempo_max=30`

**Validações:** `tempo_preparo_min` deve ser maior que 0; `porcoes` deve estar entre 1 e 50.

## Exemplos de requisição para cada verbo [PLACEHOLDER]

### POST /api/receitas/
Requisição:
```json
{ ... }
```
Resposta (201):
```json
{ ... }
```

## Considerações Finais

Este projeto foi criado para oferecer um espaço em que seja possível criar, compartilhar e modificar receitas. 

Os integrantes:

- Gabriel Luis Dantas Matos
- Júlio César Silva Oliveira
- Jardison Ferreira Rocha
- José Guilherme Magalhães De Almeida
- João Marcos Sousa Almeida