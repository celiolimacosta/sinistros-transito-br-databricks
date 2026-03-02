# Databricks notebook source
# MAGIC %sql
# MAGIC CREATE CATALOG IF NOT EXISTS seguranca_viaria_br;
# MAGIC USE CATALOG seguranca_viaria_br;
# MAGIC
# MAGIC CREATE SCHEMA IF NOT EXISTS sinistros_transito;
# MAGIC USE SCHEMA sinistros_transito;
# MAGIC

# COMMAND ----------

import re
from functools import reduce

ARQUIVOS = [
  "/Volumes/workspace/default/sinistros_transito/raw/datatran2021.csv",
  "/Volumes/workspace/default/sinistros_transito/raw/datatran2022.csv",
  "/Volumes/workspace/default/sinistros_transito/raw/datatran2023.csv",
  "/Volumes/workspace/default/sinistros_transito/raw/datatran2024.csv",
  "/Volumes/workspace/default/sinistros_transito/raw/datatran2025.csv",
]

def limpar_coluna(c):
  c = c.strip().lower()
  c = re.sub(r"[^a-z0-9_]", "_", c)
  c = re.sub(r"_+", "_", c).strip("_")
  return c

dfs = []
for arquivo in ARQUIVOS:
  df = (spark.read
    .option("header", "true")
    .option("sep", ";")
    .option("encoding", "ISO-8859-1")
    .csv(arquivo)
  )
  df = df.toDF(*[limpar_coluna(c) for c in df.columns])
  dfs.append(df)

bronze = reduce(lambda a, b: a.unionByName(b), dfs)

bronze.write \
  .mode("overwrite") \
  .format("delta") \
  .saveAsTable("bronze_sinistros")
