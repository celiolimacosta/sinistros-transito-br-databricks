# Sinistros de Trânsito no Brasil (2021–2025)

Análise de sinistros registrados nas rodovias federais brasileiras utilizando **Databricks** e **Arquitetura Medallion**.

---

## Sobre o Projeto

Os dados são públicos, disponibilizados pela **Polícia Rodoviária Federal (PRF)** e cobrem o período de 2021 a 2025 (2025 até novembro). O projeto processa cinco arquivos CSV anuais em um pipeline ELT completo, organizado em três capítulos analíticos com complexidade crescente.

O recorte 2021–2025 é intencional: anos anteriores a 2021 incluiriam as distorções de 2020 (pandemia) e refletiriam um contexto regulatório e de mobilidade diferente do atual.

---

## Arquitetura

```
Fonte          Bronze              Silver               Gold
──────         ──────              ──────               ──────
5 CSVs    →   Consolidação    →   Limpeza          →   Agregações
PRF            Delta Lake          Enriquecimento       Capítulo 3
                                   Capítulos 1 e 2
```

| Camada | Tabela | Descrição |
|--------|--------|-----------|
| Bronze | `bronze_sinistros` | 5 CSVs consolidados, dados brutos |
| Silver | `silver_sinistros` | Tipagem, colunas derivadas, filtros de qualidade |
| Gold | `gold_tipos_acidente` | Letalidade por tipo de acidente |
| Gold | `gold_condicoes_meteorologicas` | Severidade por condição climática |
| Gold | `gold_condicoes_pista` | Risco por traçado de via |
| Gold | `gold_matriz_risco` | Combinações tipo × clima mais letais |

---

## Estrutura do Repositório

```
├── data/
│   └── README.md                                  # Instruções para download dos CSVs
│
└── sinistros_transito/
    ├── 01_ingestao_bronze.py                      # Consolida 5 CSVs → Bronze (Delta Lake)
    ├── 02_analise_qualidade_bronze.ipynb          # Validação de integridade dos dados
    ├── 03_transformacao_silver.ipynb              # Tipagem, derivação de colunas → Silver
    │
    ├── 04_capitulo1_analise_exploratoria.ipynb    # Cap 1: distribuição por estado, tipo e dia
    ├── 05_capitulo2_evolucao_temporal.ipynb       # Cap 2: evolução anual, sazonalidade, estados, mortalidade
    │
    ├── 06_agregacoes_gold.ipynb                   # Cria as 4 tabelas Gold
    └── 07_capitulo3_severidade.ipynb              # Cap 3: tipos, clima, pista e combinações de risco
```
---

## Capítulos

### Capítulo 1 - Visão Geral
Exploração inicial. Distribuição dos sinistros por estado, tipo e dia da semana.

### Capítulo 2 - Evolução Temporal
Análise da variação dos sinistros entre 2021 e 2025, com foco em tendências anuais, sazonalidade e comparações regionais. Aplicação de princípios de *storytelling* com dados segundo a Cole Nussbaumer Knaflic.

**Principais achados:**
- Sinistros cresceram 13,3% entre 2021 e 2024
- Julho, outubro e dezembro concentram os maiores volumes
- RJ cresceu 25,8% enquanto SC reduziu 6,3% (vs. 2021)
- Taxa de mortalidade caiu de 3,36% para 3,24% (−3,6%)

### Capítulo 3 - Severidade e Perfil de Risco
Análises de severidade utilizando a camada Gold. Identifica quais tipos de acidente, condições climáticas e traçados de via concentram maior proporção de mortes.

**Principais achados:**
- Colisão frontal: tipo mais letal (38,6% de letalidade)
- Nevoeiro/Neblina: condição climática mais letal (13,8%)
- Pontes: traçado de via mais letal (12,1%)
- Combinação mais perigosa: Atropelamento de Pedestre + Nevoeiro (61,5%)

---

## Stack Técnica

| Tecnologia | Uso |
|---|---|
| Databricks Community Edition | Processamento e orquestração |
| Delta Lake (DBFS) | Armazenamento em camadas |
| PySpark + Spark SQL | Transformações e queries |
| Matplotlib | Visualizações |
| Arquitetura Medallion | Organização Bronze / Silver / Gold |

---

## Dados

- **Fonte:** [Portal de Dados Abertos da PRF](https://dados.gov.br/dados/conjuntos-dados/sinistros-de-transito-agrupados-por-ocorrencia)
- **Período:** Janeiro de 2021 a Novembro de 2025
- **Granularidade:** Registro individual por sinistro
- **Cobertura:** Rodovias federais brasileiras
