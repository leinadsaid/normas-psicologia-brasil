#!/usr/bin/env python3
"""Busca local na base aberta de normas da Psicologia.

Uso: python3 scripts/buscar.py "envolvimento pessoal"
"""
import json
import pathlib
import re
import sys
import unicodedata

BASE = pathlib.Path(__file__).resolve().parent.parent


def normalizar(texto):
    texto = unicodedata.normalize("NFKD", texto.lower())
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9 ]", " ", texto)


def carregar(pasta):
    itens = []
    for arquivo in sorted((BASE / pasta).glob("*.json")):
        itens.append(json.loads(arquivo.read_text(encoding="utf-8")))
    return itens


def pontuar(consulta, textos):
    consulta_norm = normalizar(consulta)
    paradas = {"posso", "como", "qual", "quais", "para", "com", "sem", "uma", "outro", "outra", "paciente", "psicologo", "psicologa", "atender", "atendimento"}
    palavras = [p for p in consulta_norm.split() if len(p) > 2 and p not in paradas]
    pontos = 0
    for texto in textos:
        texto_norm = normalizar(str(texto))
        if consulta_norm.strip() and consulta_norm.strip() in texto_norm:
            pontos += 10
        for palavra in palavras:
            if palavra in texto_norm:
                pontos += 1
    return pontos


def main():
    if len(sys.argv) < 2:
        print('Uso: python3 scripts/buscar.py "sua pergunta"')
        return 2
    consulta = " ".join(sys.argv[1:])
    normas = carregar("data/normas")
    temas = carregar("data/temas")
    por_id = {n["id"]: n for n in normas}

    resultados_tema = []
    for tema in temas:
        textos = [tema["titulo"], tema["pergunta"], tema["resposta_clara"]] + tema.get("sinonimos", [])
        pontos = pontuar(consulta, textos)
        if pontos:
            resultados_tema.append((pontos, tema))

    resultados_norma = []
    for norma in normas:
        textos = [norma["titulo"], norma["tema"], norma["resumo"]] + norma.get("pontos", []) + norma.get("perguntas", [])
        pontos = pontuar(consulta, textos)
        if pontos:
            resultados_norma.append((pontos, norma))

    if not resultados_tema and not resultados_norma:
        print("Não achei na base aberta atual.")
        print("Isso não significa que a norma não existe. Abra uma issue com o tema e a fonte oficial.")
        return 0

    resultados_tema = sorted(resultados_tema, reverse=True, key=lambda x: x[0])
    if resultados_tema:
        corte = max(3, resultados_tema[0][0] * 0.5)
        resultados_tema = [r for r in resultados_tema if r[0] >= corte]
    for pontos, tema in resultados_tema:
        print(f"Tema: {tema['titulo']}")
        print(tema["resposta_clara"])
        print("Artigos:", "; ".join(tema.get("artigos", [])))
        for norma_id in tema.get("normas", []):
            norma = por_id.get(norma_id)
            if norma:
                print(f"- {norma['orgao']} {norma['tipo']} {norma['numero']}/{norma['ano']}: {norma['titulo']} ({norma['situacao']})")
                print(f"  Fonte oficial: {norma['fonte_oficial']}")
        print()

    mostradas = set()
    for pontos, tema in resultados_tema:
        mostradas.update(tema.get("normas", []))
    resultados_norma = sorted(resultados_norma, reverse=True, key=lambda x: x[0])
    if resultados_norma:
        corte = max(3, resultados_norma[0][0] * 0.5)
        resultados_norma = [r for r in resultados_norma if r[0] >= corte]
    for pontos, norma in resultados_norma:
        if norma["id"] in mostradas:
            continue
        print(f"{norma['orgao']} {norma['tipo']} {norma['numero']}/{norma['ano']}: {norma['titulo']} ({norma['situacao']})")
        print(norma["resumo"])
        print(f"Fonte oficial: {norma['fonte_oficial']}")
        print(f"Última conferência: {norma['ultima_conferencia']}")
        print()
    print("Consulta organizada da norma oficial. Não é parecer jurídico nem supervisão clínica.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
