# ME.Valida

[![CI](https://github.com/rodrigomateus-tech/me-valida/actions/workflows/ci.yml/badge.svg)](https://github.com/rodrigomateus-tech/me-valida/actions/workflows/ci.yml)

Valida um fornecedor para homologação a partir do CNPJ e do tipo de compra, com dados públicos da Receita Federal. O resultado é **APTO**, **INAPTO** (com todos os motivos) ou **NÃO VERIFICADO** (com a causa).

Feito por Rodrigo, Gyan e Grazielle (veja [Autoria](#autoria)).

## Experimente

A forma mais rápida de testar é a **demonstração**: ela usa empresas fictícias no lugar da Receita Federal, então funciona sem internet e sem limite de consultas. A página mostra uma faixa amarela avisando que os dados não são reais.

[![Abrir no GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/rodrigomateus-tech/me-valida?quickstart=1)

- **No navegador, sem instalar nada:** clique no botão acima (precisa de uma conta do GitHub). O Codespaces prepara o ambiente e abre a demonstração sozinho; se a aba não abrir, vá em **Ports** e abra a porta 5000.
- **Na sua máquina** (Python 3.11 ou mais novo), na raiz do repositório:

  ```bash
  sh scripts/demo.sh                                       # Linux ou macOS
  powershell -ExecutionPolicy Bypass -File scripts\demo.ps1  # Windows
  ```

  O script cria o ambiente virtual, instala as dependências e abre `http://127.0.0.1:5000`.

Na tela, use estes CNPJs:

| CNPJ | Tipo de compra | Resultado |
| :--- | :--- | :--- |
| `11.222.333/0001-81` | Informática | APTO pelo CNAE principal |
| `12.345.678/0001-95` | Material de escritório | APTO pelo CNAE secundário |
| `45.987.321/0001-60` | Informática | INAPTO com 3 motivos |
| `99.888.777/0001-00` | qualquer | INAPTO: CNPJ não encontrado |
| `22.111.000/0001-00` | qualquer | NÃO VERIFICADO: tempo limite |
| `11.111.111/1111-11` | qualquer | INAPTO: CNPJ inválido |

| APTO | INAPTO |
| :---: | :---: |
| ![Cartão APTO na demonstração](docs/imagens/demo-apto.png) | ![Cartão INAPTO com 3 motivos na demonstração](docs/imagens/demo-inapto.png) |

Para consultar empresas reais na Receita Federal, siga o tutorial abaixo.

## Comece aqui (tutorial)

Precisa de Python 3.11 ou mais novo. Todos os comandos rodam na raiz do repositório.

1. Crie o ambiente virtual e instale as dependências:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate        # Windows
   source .venv/bin/activate     # Linux ou macOS
   pip install -r requirements-dev.txt
   ```

   O `requirements-dev.txt` instala a aplicação, os testes e o lint. Para só usar a aplicação, basta o `requirements.txt`.

2. Abra a aplicação:

   ```bash
   flask --app validador.web run
   ```

3. Acesse `http://127.0.0.1:5000` no navegador.
4. Informe o CNPJ `00.117.351/0001-87`, escolha o tipo **Informática** e clique em **Validar**.
5. Veja o resultado: um cartão **INAPTO** com o motivo "Nenhum CNAE da empresa atende ao tipo de compra Informática". A empresa existe e está ativa, mas atua em desenvolvimento de software, que não está entre os ramos aceitos para Informática.

Sem internet, ou com a Receita Federal fora do ar, use o modo de demonstração (veja os guias).

## Como fazer (guias)

- **Validar um fornecedor:** com a aplicação aberta, informe o CNPJ (com ou sem pontuação), escolha o tipo de compra e clique em **Validar**. Se o resultado for INAPTO, repasse ao fornecedor todos os motivos listados. Se for NÃO VERIFICADO, leia a causa e clique em **Tentar novamente**.
- **Rodar os testes:**

  ```bash
  pytest -q
  ```

  Os testes não acessam a internet: a Receita Federal é simulada por um dublê.
- **Conferir o código com o lint:**

  ```bash
  ruff check .
  ```

  O GitHub Actions roda `ruff check` e `pytest -q` a cada push e pull request na `main` (`.github/workflows/ci.yml`).
- **Demonstrar sem internet:** abra a aplicação no modo de demonstração, que usa dados fictícios no lugar da Receita Federal. A página mostra um aviso amarelo no topo.

  ```bash
  set ME_VALIDA_DEMO=1                   # Windows (cmd)
  $env:ME_VALIDA_DEMO = "1"              # Windows (PowerShell)
  export ME_VALIDA_DEMO=1                # Linux ou macOS
  flask --app validador.web run
  ```

  | CNPJ | Tipo de compra | Resultado |
  | :--- | :--- | :--- |
  | `11.222.333/0001-81` | Informática | APTO pelo CNAE principal |
  | `12.345.678/0001-95` | Material de escritório | APTO pelo CNAE secundário |
  | `45.987.321/0001-60` | Informática | INAPTO com 3 motivos (a partir de março de 2027, 2: a empresa completa 180 dias) |
  | `99.888.777/0001-00` | qualquer | INAPTO: CNPJ não encontrado |
  | `22.111.000/0001-00` | qualquer | NÃO VERIFICADO: tempo limite |
  | `11.111.111/1111-11` | qualquer | INAPTO: CNPJ inválido (não consulta) |

  Qualquer outro CNPJ válido dá NÃO VERIFICADO, porque não está entre os dados fictícios.
- **Incluir um tipo de compra:** acrescente uma tabela em `tipos_compra.toml` e recarregue a página, sem reiniciar a aplicação:

  ```toml
  [limpeza]
  nome = "Limpeza"
  cnaes = ["4649-4/08", "8121-4/00"]
  ```

- **Usar outro arquivo de tipos:** defina `TIPOS_COMPRA_CONFIG` antes de abrir a aplicação.

  ```bash
  set TIPOS_COMPRA_CONFIG=C:\caminho\tipos.toml      # Windows (cmd)
  export TIPOS_COMPRA_CONFIG=/caminho/tipos.toml     # Linux ou macOS
  ```

## Referência

### Comandos

| Comando | O que faz |
| :--- | :--- |
| `pip install -r requirements.txt` | Instala só o que a aplicação usa: `flask`, `requests` e `tzdata` |
| `pip install -r requirements-dev.txt` | Instala também `pytest` e `ruff` |
| `flask --app validador.web run` | Abre a aplicação em `http://127.0.0.1:5000` (só neste computador) |
| `pytest -q` | Roda todos os testes, sem acesso à internet |
| `ruff check .` | Confere estilo, imports e erros comuns (configuração em `ruff.toml`) |

### Rotas

| Rota | Método | Campos | Resposta |
| :--- | :--- | :--- | :--- |
| `/` | GET | nenhum | Página com o formulário |
| `/validar` | POST | `cnpj`, `tipo` (a chave do tipo, ex.: `informatica`) | Página com o resultado ou com as mensagens dos campos. Sem um dos campos, responde HTTP 400 com a página "Requisição inválida" |

### Variáveis de ambiente

| Variável | Descrição | Padrão |
| :--- | :--- | :--- |
| `TIPOS_COMPRA_CONFIG` | Caminho do arquivo de tipos de compra | `tipos_compra.toml` da pasta onde a aplicação foi aberta; se não houver, o da raiz do projeto |
| `ME_VALIDA_DEMO` | `1` liga o modo de demonstração, com dados fictícios e sem consulta à Receita Federal | desligado |

### Arquivo de tipos de compra

Cada tabela é um tipo. A chave (ex.: `[informatica]`) é o valor enviado no campo `tipo`.

| Campo | Descrição |
| :--- | :--- |
| `nome` | Nome que aparece na lista da página |
| `cnaes` | CNAEs aceitos, entre aspas, com ou sem pontuação (7 dígitos) |

### Resultados

| Status | Quando | O que a página mostra |
| :--- | :--- | :--- |
| APTO | Nenhuma regra falhou | O CNAE que atendeu ao ramo (principal ou secundário) |
| INAPTO | CNPJ inválido, CNPJ não encontrado na Receita ou ao menos uma regra falhou | De 1 a 3 motivos, numerados |
| NÃO VERIFICADO | A consulta à Receita falhou ou a data de abertura veio no futuro | A causa e o botão **Tentar novamente** |

### Regras (aplicadas todas, nesta ordem)

| Regra | Passa quando | Motivo de reprovação |
| :--- | :--- | :--- |
| Situação cadastral | Situação `ATIVA` | `Situação cadastral: <SITUAÇÃO> (exigido: ATIVA)` |
| Tempo de abertura | 180 dias ou mais, no horário de Brasília | `Empresa aberta há <N> dias (mínimo: 180 dias)` |
| Ramo da compra | CNAE principal ou algum secundário está no tipo de compra | `Nenhum CNAE da empresa atende ao tipo de compra <nome>` |

### Causas de NÃO VERIFICADO

| Situação | Causa mostrada |
| :--- | :--- |
| Sem resposta em 10 segundos | `Tempo limite atingido: a Receita Federal não respondeu em 10 segundos.` |
| Sem conexão | `Não foi possível conectar à Receita Federal. Verifique a conexão e tente novamente.` |
| Excesso de consultas (HTTP 429) | `Limite de consultas à Receita Federal atingido. Aguarde alguns minutos.` |
| Outro erro HTTP | `A Receita Federal não respondeu corretamente (erro <código>). Tente novamente.` |
| Resposta que não é JSON | `A resposta da Receita Federal não pôde ser lida.` |
| Dado obrigatório ausente | `A resposta da Receita Federal veio sem <informação>.` |
| Data de abertura no futuro | `Data de abertura inconsistente: a Receita Federal informou uma data posterior à consulta.` |

## Por que funciona assim (explicação)

- [`docs/design.md`](docs/design.md): arquitetura, contrato com a BrasilAPI e alternativas consideradas (ReceitaWS, base local da Receita, JSON, Streamlit, React).
- [`docs/prd.md`](docs/prd.md): o problema da homologação manual e as decisões de produto, como listar todos os motivos e não só o primeiro.
- [`docs/constitution.md`](docs/constitution.md): os princípios do projeto, como "falha técnica nunca decide pelo fornecedor", que é a razão de existir o NÃO VERIFICADO.
- [`specs/`](specs/): uma spec por funcionalidade (001 consulta à Receita, 002 validação, 003 tela), cada uma com `plan.md` e `tasks.md`.
- [`docs/revisao.md`](docs/revisao.md): o que o trio aceitou, corrigiu e rejeitou do que a IA produziu, e as evidências dos testes.

## Como foi construído

O ME.Valida é o projeto final do módulo **Especificar e Construir com IA**. Ele foi feito com desenvolvimento orientado a especificação: os documentos vieram antes do código, e o código foi escrito com um agente de IA, sempre a partir deles.

1. **Constituição** ([`docs/constitution.md`](docs/constitution.md)): os princípios que nenhuma decisão pode quebrar.
2. **PRD** ([`docs/prd.md`](docs/prd.md)) e **design** ([`docs/design.md`](docs/design.md)): o problema, as regras e a arquitetura.
3. **Protótipo** ([`docs/prototipo/`](docs/prototipo/)): a tela testada antes de existir.
4. **Uma spec por funcionalidade** ([`specs/`](specs/)): `spec.md` (o quê e o porquê), `plan.md` (o como) e `tasks.md` (os passos).
5. **TDD com o agente:** cada tarefa começa com um teste que falha. O trio revisou o que a IA produziu e registrou o que aceitou, corrigiu e rejeitou em [`docs/revisao.md`](docs/revisao.md).

## Autoria

Rodrigo, Gyan e Grazielle.

## Licença

[MIT](LICENSE).
