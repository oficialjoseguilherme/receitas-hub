# receitas-hub

Receitas-Hub é uma API que possibilita a criação de uma **comunidade com o fim de compartillhar receitas culinárias**. 

## Requerimentos e instalação

- `Python 3.<X>+`
- `asgiref` 3.13.0
- `Django` 6.1.3
- `djangorestframework` 3.18.3
- `sqlparse` 0.6.1
- `tzdata` 2026.6

Para instalar Receitas-Hub, execute:

```bash 
git clone https://github.com/oficialjoseguilherme/receitas-hub.git
```

Após clonar o repositório, mude para o diretório do projeto com `cd receitas-hub` e crie o ambiente virtual com o comando

```bash
python -m venv venv 
```

Então, ative o ambiente virtual com

```bash
source .venv/bin/activate      # Linux
.venv\Scripts\activate         # Windows
```

e instale os requerimentos com

```bash
pip install -r requirements.txt
```



## Endpoints [PLACEHOLDER]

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