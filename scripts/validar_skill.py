#!/usr/bin/env python3
"""Valida a estrutura básica de uma skill do Claude.

Uso:
    python3 scripts/validar_skill.py <pasta-da-skill>

Confere:
  - se existe SKILL.md
  - se o frontmatter YAML abre e fecha com ---
  - se há `name` e `description`
  - se o `name` usa só minúsculas, números e hífens, tem até 64 caracteres,
    não contém "anthropic"/"claude" e é igual ao nome da pasta
  - se a `description` tem até 1024 caracteres e não contém < ou >
  - se o corpo não é grande demais (aviso acima de 500 linhas)
  - se arquivos citados no SKILL.md (scripts/, references/, assets/) existem
Usa apenas a biblioteca padrão do Python.
"""
import re
import sys
from pathlib import Path

VERDE, AMARELO, VERMELHO, FIM = "\033[32m", "\033[33m", "\033[31m", "\033[0m"


def ler_frontmatter(texto):
    if not texto.startswith("---"):
        return None, texto
    partes = texto.split("\n")
    for i, linha in enumerate(partes[1:], start=1):
        if linha.strip() == "---":
            campos = {}
            chave = None
            for l in partes[1:i]:
                m = re.match(r"^([A-Za-z_-]+):\s*(.*)$", l)
                if m:
                    chave = m.group(1)
                    campos[chave] = m.group(2).strip().strip('"').strip("'")
                elif chave and l.startswith((" ", "\t")):
                    campos[chave] += " " + l.strip()
            return campos, "\n".join(partes[i + 1:])
    return None, texto


def main():
    if len(sys.argv) != 2:
        sys.exit("Uso: python3 scripts/validar_skill.py <pasta-da-skill>")

    pasta = Path(sys.argv[1]).resolve()
    erros, avisos = [], []

    arquivo = pasta / "SKILL.md"
    if not arquivo.is_file():
        sys.exit(f"{VERMELHO}✗ Não encontrei {arquivo}{FIM}")

    texto = arquivo.read_text(encoding="utf-8")
    campos, corpo = ler_frontmatter(texto)

    if campos is None:
        erros.append("O SKILL.md precisa começar com um frontmatter entre linhas '---'.")
        campos = {}

    nome = campos.get("name", "")
    desc = campos.get("description", "")

    if not nome:
        erros.append("Falta o campo `name`.")
    else:
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", nome):
            erros.append(f"`name` inválido ({nome!r}): use só minúsculas, números e hífens.")
        if len(nome) > 64:
            erros.append(f"`name` tem {len(nome)} caracteres (máximo 64).")
        if "anthropic" in nome or "claude" in nome:
            erros.append("`name` não pode conter 'anthropic' nem 'claude'.")
        if nome != pasta.name:
            avisos.append(f"`name` ({nome}) é diferente do nome da pasta ({pasta.name}).")

    if not desc:
        erros.append("Falta o campo `description`.")
    else:
        if len(desc) > 1024:
            erros.append(f"`description` tem {len(desc)} caracteres (máximo 1024).")
        if "<" in desc or ">" in desc:
            erros.append("`description` não pode conter '<' ou '>'.")
        if len(desc) < 80:
            avisos.append("`description` muito curta: diga o que a skill faz E quando usar.")
        if not re.search(r"\b(use|usar|quando|sempre que)\b", desc, re.IGNORECASE):
            avisos.append("`description` não parece dizer QUANDO usar a skill (ex.: 'Use sempre que…').")
        if "[" in desc and "]" in desc:
            avisos.append("`description` parece ter marcadores do modelo ([...]) não preenchidos.")

    linhas = corpo.count("\n") + 1
    if linhas > 500:
        avisos.append(f"Corpo com {linhas} linhas: considere mover detalhes para references/.")
    if not corpo.strip():
        erros.append("O SKILL.md não tem instruções depois do frontmatter.")

    for ref in sorted(set(re.findall(r"((?:scripts|references|assets)/[\w./-]+)", corpo))):
        ref = ref.rstrip(".")
        if not (pasta / ref).exists():
            avisos.append(f"O SKILL.md cita `{ref}`, mas o arquivo não existe.")

    print(f"Validando: {pasta.name}")
    for e in erros:
        print(f"  {VERMELHO}✗ {e}{FIM}")
    for a in avisos:
        print(f"  {AMARELO}! {a}{FIM}")
    if erros:
        sys.exit(f"{VERMELHO}Skill inválida ({len(erros)} erro(s)).{FIM}")
    print(f"  {VERDE}✓ Skill válida{FIM}" + (f" ({len(avisos)} aviso(s))" if avisos else ""))


if __name__ == "__main__":
    main()
