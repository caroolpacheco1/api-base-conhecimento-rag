import re
from pathlib import Path


def _tokenizar(texto: str) -> set[str]:
    return {t for t in re.findall(r"[a-zà-ú0-9_]{3,}", texto.lower())}


def indexar_runbooks(pasta_docs: str = "docs") -> list[dict]:
    documentos = []
    for caminho in sorted(Path(pasta_docs).glob("*.md")):
        conteudo = caminho.read_text(encoding="utf-8")
        blocos = [b.strip() for b in conteudo.split("\n\n") if b.strip()]
        for i, bloco in enumerate(blocos, start=1):
            documentos.append(
                {
                    "fonte": f"{caminho.as_posix()}#bloco-{i}",
                    "trecho": bloco,
                    "tokens": _tokenizar(bloco),
                }
            )
    return documentos


def buscar(pergunta: str, pasta_docs: str = "docs", top_k: int = 3) -> list[dict]:
    termos_pergunta = _tokenizar(pergunta)
    if not termos_pergunta:
        return []

    resultados = []
    for doc in indexar_runbooks(pasta_docs):
        intersecao = termos_pergunta & doc["tokens"]
        if intersecao:
            score = len(intersecao) / len(termos_pergunta)
            resultados.append(
                {
                    "fonte": doc["fonte"],
                    "score": round(score, 2),
                    "trecho": doc["trecho"],
                }
            )

    resultados.sort(key=lambda r: r["score"], reverse=True)
    return resultados[:top_k]


if __name__ == "__main__":
    respostas = buscar("queda de rede dns tls")
    for item in respostas:
        print(f"[{item['score']}] {item['fonte']} -> {item['trecho'][:120]}")
