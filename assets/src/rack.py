"""Gera o rack de projetos do README. Para mudar um texto, edite UNIDADES e rode: python assets/src/rack.py"""
from html import escape
from pathlib import Path

SAIDA = Path(__file__).resolve().parents[1] / "rack"
MONO = "ui-monospace,'SF Mono','Cascadia Mono',Consolas,'DejaVu Sans Mono',monospace"
L = 800
UNIDADES = [
    ("kubuntu", "Kubuntu em 300+ estações", "Migração para Linux com Active Directory", "linux · ad · gpo"),
    ("sentinela", "Sentinela 2.0", "IA local que consulta Zabbix e GLPI", "fastapi · ollama"),
    ("mapa-cftv", "Mapa CFTV em 3D", "Demo com câmeras, cones e pontos cegos", "django · maplibre"),
    ("selos", "Selos Veiculares", "Selo em PDF e consulta por QR Code", "python · django"),
    ("vanguardeira", "Sala Vanguardeira", "60+ TV Boxes viraram estações Linux", "arm · linux"),
    ("lamina-rubra", "Lamina Rubra", "Jogo J2ME de 2007 em um motor novo", "kotlin · libgdx"),
]
CSS = f"""text{{font-family:{MONO}}}
@keyframes p{{0%,100%{{opacity:1}}50%{{opacity:.2}}}}
.d{{animation:p 1.4s steps(2) infinite}}
@media (prefers-reduced-motion:reduce){{.d{{animation:none}}}}"""


def moldura(h):
    furos = "".join(f'<rect x="{x}" y="{y}" width="8" height="8" rx="2" fill="#05090d"/>'
                    for x in (9, L - 17) for y in range(12, h - 8, 28))
    return (f'<rect width="{L}" height="{h}" fill="#070d12"/>'
            f'<rect width="26" height="{h}" fill="#1a2730"/><rect x="{L-26}" width="26" height="{h}" fill="#1a2730"/>{furos}')


def svg(h, corpo, titulo):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {L} {h}" width="{L}" height="{h}" role="img">'
            f"<title>{escape(titulo)}</title><style>{CSS}</style>{corpo}</svg>\n")


def unidade(i, nome, desc, stack):
    h = 92
    leds = "".join(
        f'<circle class="d" style="animation-delay:-{(i * 37 + k * 53) % 140 / 100}s;animation-duration:{1.1 + (i + k) % 4 * .45:.2f}s" '
        f'cx="{688 + k * 16}" cy="64" r="4" fill="{"#2ee6a8" if k < 3 else "#f2b84b"}"/>' for k in range(4))
    grade = "".join(f'<rect x="{52 + c * 11}" y="{28 + r * 13}" width="6" height="8" rx="1.5" fill="#04080b"/>'
                    for c in range(5) for r in range(3))
    return svg(h, moldura(h) + f'''<rect x="30" y="4" width="{L-60}" height="{h-8}" rx="4" fill="#101c24" stroke="#24404c"/>
<rect x="30" y="4" width="4" height="{h-8}" fill="#2ee6a8"/>{grade}
<text x="124" y="42" font-size="23" font-weight="700" fill="#eef7f9">{escape(nome)}</text>
<text x="124" y="69" font-size="16.5" fill="#a5bdc5">{escape(desc)}</text>
<text x="744" y="37" font-size="14" fill="#2ee6a8" text-anchor="end">{escape(stack)}</text>{leds}
''', f"{nome}: {desc}")


SAIDA.mkdir(exist_ok=True)
for i, (arq, nome, desc, stack) in enumerate(UNIDADES):
    (SAIDA / f"{arq}.svg").write_text(unidade(i, nome, desc, stack), encoding="utf-8")
topo = (f'<path d="M0 12a12 12 0 0 1 12-12H{L-12}a12 12 0 0 1 12 12V46H0z" fill="#1a2730"/>'
        '<text x="40" y="30" font-size="16" font-weight="700" fill="#eef7f9">RACK-01 / PROJETOS</text>'
        f'<circle class="d" cx="{L-132}" cy="25" r="5" fill="#2ee6a8"/>'
        f'<text x="{L-118}" y="30" font-size="14" fill="#2ee6a8">6 online</text>')
(SAIDA / "topo.svg").write_text(svg(46, topo, "Rack de projetos"), encoding="utf-8")
base = f'<path d="M0 0H{L}V10a12 12 0 0 1-12 12H12A12 12 0 0 1 0 10z" fill="#1a2730"/>'
(SAIDA / "base.svg").write_text(svg(22, base, "Base do rack"), encoding="utf-8")
