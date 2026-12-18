#!/usr/bin/env python3
"""Valida a base aberta: campos obrigatórios, fonte oficial e referências."""
import json
import pathlib
import sys

BASE = pathlib.Path(__file__).resolve().parent.parent
CAMPOS_NORMA = ["id", "orgao", "tipo", "numero", "ano", "titulo", "tema", "situacao", "resumo", "pontos", "perguntas", "fonte_oficial", "ultima_conferencia"]


def main():
    erros = []
    normas = {}
    for arquivo in sorted((BASE / "data/normas").glob("*.json")):
        try:
            norma = json.loads(arquivo.read_text(encoding="utf-8"))
        except Exception as exc:
            erros.append(f"{arquivo.name}: JSON inválido: {exc}")
            continue
        for campo in CAMPOS_NORMA:
            if campo not in norma or norma[campo] in ("", [], None):
                erros.append(f"{arquivo.name}: campo obrigatório vazio: {campo}")
        if norma.get("situacao") not in ("vigente", "revogada"):
            erros.append(f"{arquivo.name}: situação inválida: {norma.get('situacao')}")
        if not str(norma.get("fonte_oficial", "")).startswith("https://"):
            erros.append(f"{arquivo.name}: fonte oficial precisa ser endereço https")
        normas[norma.get("id")] = norma

    for norma in normas.values():
        revogada_por = norma.get("revogada_por")
        if revogada_por and revogada_por not in normas:
            erros.append(f"{norma['id']}: revogada_por aponta para norma inexistente: {revogada_por}")

    for arquivo in sorted((BASE / "data/temas").glob("*.json")):
        tema = json.loads(arquivo.read_text(encoding="utf-8"))
        for norma_id in tema.get("normas", []):
            if norma_id not in normas:
                erros.append(f"{arquivo.name}: tema aponta para norma inexistente: {norma_id}")
        if not tema.get("sinonimos"):
            erros.append(f"{arquivo.name}: tema sem sinônimos de busca")

    if erros:
        print("Base com problemas:")
        for erro in erros:
            print("-", erro)
        return 1
    print(f"Base válida: {len(normas)} normas conferidas.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
