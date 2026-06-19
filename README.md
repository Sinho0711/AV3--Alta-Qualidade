# Gilded Rose — Projeto de Testes

Este repositório contém uma refatoração do "Gilded Rose" em Python juntamente com uma suíte de testes automatizados.

## Requisitos

- Python 3.8 ou superior
- `pip` disponível

As dependências do projeto estão listadas em `requirements.txt`.

## Configuração (ambiente virtual)

Recomendado: criar e ativar um ambiente virtual antes de instalar dependências.

Linux / macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -r requirements.txt
```

Windows (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -U pip
pip install -r requirements.txt
```

## Estrutura do repositório

- `gilded_rose.py` — implementação principal do kata.
- `tests/` — testes unitários e de aprovação (`pytest` + `approvaltests`).
- `requirements.txt` — dependências usadas nos testes.

## Como executar o programa (modo manual)

O repositório não contém uma interface interativa extensa; para executar o módulo principal:

```bash
python3 gilded_rose.py
```

Dependendo da implementação, esse comando pode imprimir o estado dos itens ao rodar.

## Executar os testes

Os testes usam `pytest` e `approvaltests`.

Para executar todos os testes:

```bash
pytest -q
```

Para executar um único arquivo de testes (ex.: testes unitários):

```bash
pytest tests/test_gilded_rose.py -q
```

Para executar os testes de aprovação:

```bash
pytest tests/test_gilded_rose_approvals.py -q
```

### Relatório de cobertura (opcional)

Se quiser gerar relatório de cobertura:

```bash
coverage run -m pytest
coverage report -m
```

## Observações sobre aprovação

Os arquivos aprovados de saída de teste estão em `tests/approved_files/`.
Se você modificar a saída esperada intencionalmente, atualize os arquivos aprovados seguindo o fluxo padrão do `approvaltests`.

## Resolução de problemas

- Se faltar dependência: verifique se o ambiente virtual está ativado e rode `pip install -r requirements.txt`.
- Se os testes de aprovação falharem mas a mudança for intencional, atualize os arquivos aprovados com cuidado.

## Contato

Se precisar de ajuda para rodar os testes ou adaptar o projeto, abra uma issue ou entre em contato diretamente.
