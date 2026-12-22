"""Mede a resposta HTTP dos links públicos do rack, sem credenciais."""
import sys
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from time import sleep
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

from rack import UNIDADES, topo


class RackLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.destino = None
        self.links = {}

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a":
            self.destino = attrs.get("href")
        if tag == "img" and self.destino:
            src = attrs.get("src", "")
            if src.startswith("assets/rack/"):
                self.links[Path(src).stem] = self.destino

    def handle_endtag(self, tag):
        if tag == "a":
            self.destino = None


def destinos(markdown):
    leitor = RackLinks()
    leitor.feed(markdown)
    if set(leitor.links) != {item[0] for item in UNIDADES}:
        raise ValueError("Confira os links das unidades no README")
    for url in leitor.links.values():
        u = urlsplit(url)
        if u.scheme != "https" or u.netloc not in {"github.com", "lteodoro780.github.io"}:
            raise ValueError("Destino inesperado no rack")
    return leitor.links


def verificar(url):
    pedido = Request(url, headers={"User-Agent": "lteodoro780-profile-links/1.0"})
    for tentativa in range(2):
        try:
            with urlopen(pedido, timeout=12) as resposta:
                return resposta.status
        except HTTPError as erro:
            codigo = erro.code
            erro.close()
            if codigo < 500:
                return codigo
        except OSError:
            codigo = 0
        if tentativa == 0:
            sleep(2)
    return codigo


def cabecalho(resultados, agora):
    total = len(resultados)
    ok = sum(200 <= status < 300 for status in resultados)
    cor = "#2ee6a8" if ok == total else "#f2b84b" if ok else "#ff6b6b"
    return topo(f"{ok}/{total} links OK", agora.strftime("%d/%m %H:%M BRT"), cor)


if __name__ == "__main__":
    links = destinos(Path("README.md").read_text(encoding="utf-8"))
    resultados = []
    for nome, url in links.items():
        status = verificar(url)
        print(nome, status or "sem resposta", flush=True)
        resultados.append(status)
    agora = datetime.now(ZoneInfo("America/Sao_Paulo"))
    Path(sys.argv[1]).write_text(cabecalho(resultados, agora), encoding="utf-8")
