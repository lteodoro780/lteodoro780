"""Gera o trajeto de carreira do README. Para mudar uma etapa, edite ETAPAS e rode: python assets/src/trajeto.py"""
from html import escape
from pathlib import Path

SAIDA = Path(__file__).resolve().parents[1] / "trajeto.svg"
MONO = "ui-monospace,'SF Mono','Cascadia Mono',Consolas,'DejaVu Sans Mono',monospace"
# quando, título, descrição, estado: "feito", "agora" ou "proximo"
ETAPAS = [
    ("2021", "Infraestrutura de TI", "Entrada na Escola de Sargentos das Armas", "feito"),
    ("2025", "300+ estações em Linux", "Liderança da migração para Kubuntu com AD", "feito"),
    ("2025", "Linux embarcado", "Sala Vanguardeira, com 60+ TV Boxes ARM", "feito"),
    ("2026", "Software para a operação", "Selos Veiculares em Django e Sentinela 2.0", "feito"),
    ("2026", "Graduação em ADS", "Tecnólogo pela Estácio", "feito"),
    ("agora", "Terraform", "Provisionamento de infraestrutura", "agora"),
    ("agora", "Ansible", "Automação de servidores", "agora"),
    ("próximo", "AWS", "Infraestrutura em nuvem", "proximo"),
    ("próximo", "Observabilidade", "Prometheus e Grafana", "proximo"),
    ("próximo", "CI/CD", "Implantação automatizada e reversão", "proximo"),
]
VERDE, AMBAR, CINZA = "#2ee6a8", "#f2b84b", "#a5bdc5"
COR = {"feito": VERDE, "agora": AMBAR, "proximo": CINZA}
X, TOPO, PASSO = 180, 92, 68


def desenhar():
    h = TOPO + PASSO * (len(ETAPAS) - 1) + 52
    c = ""
    for i, (quando, titulo, desc, estado) in enumerate(ETAPAS):
        y, cor = TOPO + i * PASSO, COR[estado]
        if i + 1 < len(ETAPAS):
            futuro = ETAPAS[i + 1][3] == "proximo"
            traco = f'stroke="{CINZA}" stroke-dasharray="4 7"' if futuro else f'stroke="{VERDE}"'
            c += f'<path d="M{X} {y + 14}V{y + PASSO - 14}" stroke-width="3" {traco}/>'
        if estado == "agora":
            c += f'<circle class="o" cx="{X}" cy="{y}" r="14" fill="none" stroke="{cor}" stroke-width="2"/>'
        c += (f'<circle cx="{X}" cy="{y}" r="8" fill="{"#101c24" if estado == "proximo" else cor}" stroke="{cor}" stroke-width="3"/>'
              f'<text x="{X - 34}" y="{y + 6}" font-size="17" fill="{cor}" text-anchor="end">{quando}</text>'
              f'<text x="{X + 34}" y="{y - 1}" font-size="20" font-weight="700" fill="#eef7f9">{escape(titulo)}</text>'
              f'<text x="{X + 34}" y="{y + 22}" font-size="16" fill="{CINZA}">{escape(desc)}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 {h}" width="800" height="{h}" role="img">'
            f"<title>Trajeto de carreira</title><style>text{{font-family:{MONO}}}"
            "@keyframes o{0%,100%{opacity:1}50%{opacity:.2}}.o{animation:o 2.4s ease-in-out infinite}"
            "@media (prefers-reduced-motion:reduce){.o{animation:none}}</style>"
            f'<rect width="800" height="{h}" rx="12" fill="#101c24"/>'
            '<path d="M0 12a12 12 0 0 1 12-12H788a12 12 0 0 1 12 12V46H0z" fill="#1a2730"/>'
            f'<text x="36" y="30" font-size="16" font-weight="700" fill="#eef7f9">$ traceroute carreira</text>{c}</svg>\n')


SAIDA.write_text(desenhar(), encoding="utf-8")
