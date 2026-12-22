import unittest
from datetime import datetime
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree as ET

import links


class TestLinks(unittest.TestCase):
    def test_rack(self):
        readme = Path("README.md").read_text(encoding="utf-8")
        self.assertEqual(len(links.destinos(readme)), 6)
        with self.assertRaises(ValueError):
            links.destinos(readme.replace("rack/selos.svg", "rack/ausente.svg"))
        with self.assertRaises(ValueError):
            links.destinos(readme.replace("https://github.com/", "https://example.org/"))

    def test_resultados(self):
        for codigos, texto, cor in [
            ([200] * 6, "6/6", "#2ee6a8"),
            ([200, 204, 404, 503, 0, 403], "2/6", "#f2b84b"),
            ([0] * 6, "0/6", "#ff6b6b"),
        ]:
            svg = links.cabecalho(codigos, datetime(2026, 12, 22, 9, 8))
            ET.fromstring(svg)
            self.assertIn(texto + " links OK", svg)
            self.assertIn(cor, svg)
            self.assertIn("22/12 09:08 BRT", svg)

    @patch("links.sleep")
    @patch("links.urlopen", side_effect=TimeoutError)
    def test_timeout(self, abrir, pausa):
        self.assertEqual(links.verificar("https://github.com/"), 0)
        self.assertEqual(abrir.call_count, 2)
        pausa.assert_called_once()
