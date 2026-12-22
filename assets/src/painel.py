"""Gera o painel de status do README com dados reais do GitHub.

Uso: python assets/src/painel.py saida.svg   (precisa do gh autenticado)
Se uma consulta falhar, o script para com erro e o painel anterior continua no ar.
"""
import ast
import json
import subprocess
import sys
import tempfile
from datetime import datetime
from html import escape
from pathlib import Path
from zoneinfo import ZoneInfo

DONO = "lteodoro780"
FUSO = ZoneInfo("America/Sao_Paulo")
MESES = "jan fev mar abr mai jun jul ago set out nov dez".split()
# nome no painel, repositório, detalhe: "testes", "versao" ou "downloads"
SERVICOS = [
    ("sentinela", "SENTINELA-AI", "testes"),
    ("selos-veiculares", "sistema-selos-veiculares", "testes"),
    ("hermes-security", "hermes-security-portable", "versao"),
    ("lamina-rubra", "lamina-rubra", "downloads"),
]
VERDE, AMBAR, VERMELHO, CINZA = "#2ee6a8", "#f2b84b", "#ff6b6b", "#a5bdc5"
MONO = "ui-monospace,'SF Mono','Cascadia Mono',Consolas,'DejaVu Sans Mono',monospace"


def api(rota):
    r = subprocess.run(["gh", "api", f"repos/{DONO}/{rota}"], check=True, capture_output=True, text=True)
    return json.loads(r.stdout)


def data(iso):
    d = datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(FUSO)
    return f"{d.day:02d} {MESES[d.month - 1]}"


def resultado(repo, workflow):
    runs = api(f"{repo}/actions/workflows/{workflow}/runs?branch=main&status=completed&per_page=1")["workflow_runs"]
    return runs[0]["conclusion"] if runs else None


def casos(funcao):
    """Um teste com @parametrize vale um caso por valor, como o pytest conta."""
    total = 1
    for d in funcao.decorator_list:
        if isinstance(d, ast.Call) and getattr(d.func, "attr", "") == "parametrize":
            if not isinstance(d.args[1], (ast.List, ast.Tuple)):
                raise ValueError(f"parametrize sem lista literal em {funcao.name}")
            total *= len(d.args[1].elts)
    return total


def contar_testes(repo):
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["git", "clone", "-q", "--depth", "1", f"https://github.com/{DONO}/{repo}", tmp], check=True)
        return sum(casos(n) for p in Path(tmp).rglob("test*.py") for n in ast.walk(ast.parse(p.read_text(encoding="utf-8")))
                   if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith("test_"))


def baixados(repo):
    """Soma os downloads de todas as versões, sem contar o arquivo de checksums."""
    total, pagina = 0, 1
    while versoes := api(f"{repo}/releases?per_page=100&page={pagina}"):
        total += sum(a["download_count"] for v in versoes for a in v["assets"] if "SHA256" not in a["name"])
        pagina += 1
    return total


def coletar():
    detalhes = {
        "testes": lambda r: f"{contar_testes(r)} testes",
        "versao": lambda r: api(f"{r}/releases/latest")["tag_name"],
        "downloads": lambda r: f"{baixados(r)} downloads",
    }
    linhas = []
    for nome, repo, tipo in SERVICOS:
        mudou = data(api(f"{repo}/commits/main")["commit"]["committer"]["date"])
        if tipo == "downloads":  # projeto sem CI: o que se verifica é a versão publicada
            cor, texto = VERDE, "publicado"
        else:
            cor, texto = {"success": (VERDE, "ci ok"), "failure": (VERMELHO, "ci falhou"),
                          None: (CINZA, "sem ci")}.get(resultado(repo, "ci.yml"), (AMBAR, "ci incerto"))
        linhas.append((nome, cor, texto, mudou, detalhes[tipo](repo)))
    return linhas


def desenhar(linhas):
    x, passo, topo = (36, 280, 470, 610), 44, 104
    h = topo + passo * len(linhas) - 8
    agora = datetime.now(FUSO)
    hoje = f"{agora.day:02d} {MESES[agora.month - 1]} {agora.year}"
    c = "".join(f'<text x="{p}" y="76" font-size="14" fill="{CINZA}">{t}</text>'
                for p, t in zip(x, ("SERVIÇO", "ESTADO", "MUDOU EM", "DETALHE")))
    for i, (nome, cor, estado, mudou, detalhe) in enumerate(linhas):
        y = topo + i * passo
        c += (f'<path d="M20 {y - 14}H780" stroke="#24404c"/>'
              f'<text x="{x[0]}" y="{y + 14}" font-size="18" font-weight="700" fill="#eef7f9">{escape(nome)}</text>'
              f'<circle class="d" cx="{x[1] + 6}" cy="{y + 8}" r="6" fill="{cor}"/>'
              f'<text x="{x[1] + 22}" y="{y + 14}" font-size="17" fill="{cor}">{estado}</text>'
              f'<text x="{x[2]}" y="{y + 14}" font-size="17" fill="#eef7f9">{mudou}</text>'
              f'<text x="{x[3]}" y="{y + 14}" font-size="17" fill="#eef7f9">{escape(detalhe)}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 {h}" width="800" height="{h}" role="img">'
            f"<title>Status dos projetos em {hoje}</title><style>text{{font-family:{MONO}}}"
            "@keyframes p{0%,100%{opacity:1}50%{opacity:.35}}.d{animation:p 2.4s ease-in-out infinite}"
            "@media (prefers-reduced-motion:reduce){.d{animation:none}}</style>"
            f'<rect width="800" height="{h}" rx="12" fill="#101c24"/>'
            '<path d="M0 12a12 12 0 0 1 12-12H788a12 12 0 0 1 12 12V46H0z" fill="#1a2730"/>'
            '<text x="36" y="30" font-size="16" font-weight="700" fill="#eef7f9">NOC / STATUS</text>'
            f'<text x="764" y="30" font-size="14" fill="{CINZA}" text-anchor="end">atualizado em {hoje}</text>{c}</svg>\n')


if __name__ == "__main__":
    dados = coletar()
    for linha in dados:
        print(*linha, sep=" | ")
    Path(sys.argv[1]).write_text(desenhar(dados), encoding="utf-8")
