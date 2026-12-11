"""Reescreve o índice do README a partir das notas (título = primeira linha com #)."""
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SECOES = {"deteccao": "Detecção", "web": "Web", "linux": "Linux", "redes": "Redes"}
INICIO, FIM = "<!-- indice:inicio -->", "<!-- indice:fim -->"


def titulo(nota):
    for linha in nota.read_text(encoding="utf-8").splitlines():
        if linha.startswith("# "):
            return linha[2:].strip()
    return nota.stem


def indice():
    blocos = []
    pastas = sorted((p for p in RAIZ.iterdir() if p.is_dir() and not p.name.startswith(".") and p.name != "scripts"),
                    key=lambda p: (p.name not in SECOES, p.name))
    for pasta in pastas:
        notas = sorted(pasta.glob("*.md"))
        if not notas:
            continue
        itens = "\n".join(f"- [{titulo(n)}]({pasta.name}/{n.name})" for n in notas)
        blocos.append(f"### {SECOES.get(pasta.name, pasta.name.capitalize())}\n\n{itens}")
    total = sum(len(list(p.glob("*.md"))) for p in pastas)
    return f"{INICIO}\n{total} notas\n\n" + "\n\n".join(blocos) + f"\n{FIM}"


readme = RAIZ / "README.md"
texto = readme.read_text(encoding="utf-8")
a, b = texto.index(INICIO), texto.index(FIM) + len(FIM)
readme.write_text(texto[:a] + indice() + texto[b:], encoding="utf-8")
print("índice atualizado")
