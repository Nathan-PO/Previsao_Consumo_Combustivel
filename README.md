# Previsão de Consumo de Combustível

Projeto para análise e previsão do consumo de combustível  usando modelos de machine learning e visualizações interativas.

## Visão geral

Este repositório contém código e recursos para treinar modelos que prevêem o consumo de combustível (por exemplo, milhas por galão — MPG), além de algumas páginas/plots para visualizar resultados.

Arquivos principais:

- `app_mpg.py`: script principal (possivelmente servidor/runner) para treinar/servir o modelo.
- `index.html`: página HTML de interface/visualização localizada na raiz.
- `plots/`: pasta com gráficos gerados pelo projeto.
- `curl/`: (ex.: exemplos de chamadas `curl` para API ou coletar dados).

## Pré-requisitos

- Python 3.8+ (recomendado)
- Recomenda-se criar um ambiente virtual antes de instalar dependências.

Dependências típicas (instale conforme o seu uso):

```
pip install pandas numpy scikit-learn matplotlib seaborn
# Se houver servidor web/API
pip install flask
```

Observação: se houver um `requirements.txt` no repositório, utilize `pip install -r requirements.txt`.

## Instalação (Windows PowerShell)

1. Criar e ativar ambiente virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate
```

2. Instalar dependências:

```powershell
pip install -r requirements.txt
# ou instale manualmente as bibliotecas listadas na seção Pré-requisitos
```

## Executando o projeto

As instruções abaixo são genéricas; adapte de acordo com o comportamento de `app_mpg.py`.

- Para executar o script principal:

```powershell
python app_mpg.py
```

- Se `app_mpg.py` iniciar uma API/servidor, abra o navegador em `http://localhost:5000/` (ou porta indicada no script) e utilize `index.html` como front-end, se aplicável.

- Para visualizar gráficos gerados localmente, abra arquivos em `plots/` na pasta do projeto.

## Estrutura recomendada de dados

- Caso seu pipeline espere um dataset, coloque-o em `data/` (não incluído por padrão).
- Exemplo de formato esperado: CSV com colunas como `mpg`, `cylinders`, `displacement`, `horsepower`, `weight`, `acceleration`, `model_year`, `origin`.

## Exemplos de uso

- Gerar predições via linha de comando ou endpoint (exemplo com `curl`):

```powershell
# Exemplo hipotético de chamada para um endpoint local
curl -X POST http://localhost:5000/predict -H "Content-Type: application/json" -d "{\"cylinders\":4,\"displacement\":140,\"horsepower\":90,\"weight\":2264,\"acceleration\":15.5,\"model_year\":82,\"origin\":1}"
```

Adapte o JSON ao formato que sua API espera (veja `curl/` para exemplos existentes).

## Boas práticas e notas

- Versione os modelos gerados (hash/versão) e os conjuntos de dados se planeja reproduzir resultados.
- Adicione um `requirements.txt` fixando versões se for compartilhar o projeto.
- Considere adicionar `README` em inglês se for distribuir para público internacional.

## Contribuições

1. Abra uma issue descrevendo a sugestão ou bug.
2. Faça um fork, implemente a alteração e submeta um Pull Request.

## Licença

Adicione aqui a licença do projeto (ex.: `MIT`, `GPL-3.0`) ou indique que está sob uso privado.

## Contato

Para dúvidas e contribuições, deixe seu contato no repositório ou descreva como preferir ser contatado.

---

Se quiser, eu posso:

- Ajustar o `README.md` com descrição mais detalhada do `app_mpg.py` (o que o script faz exatamente).
- Gerar um `requirements.txt` com as dependências exatas após você confirmar as bibliotecas usadas.
- Adicionar instruções específicas de execução se me enviar o conteúdo de `app_mpg.py`.
