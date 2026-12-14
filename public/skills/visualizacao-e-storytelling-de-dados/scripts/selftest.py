#!/usr/bin/env python3
"""Testes dos scripts da skill. Somente biblioteca padrão.

Uso:
  python scripts/selftest.py

Código de saída: 0 se todos os testes passam; 1 caso contrário.
"""
import contextlib
import io
import os
import sys
import tempfile
import unittest

DIRETORIO = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, DIRETORIO)

import check_numeric_claims as cnc  # noqa: E402
import contrast_check as cc  # noqa: E402


def executar_em_silencio(funcao, *args):
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        codigo = funcao(*args)
    return codigo, buffer.getvalue()


class TestesContraste(unittest.TestCase):
    def test_parse_hex_aceita_formatos_curtos_e_longos(self):
        self.assertEqual(cc.parse_hex("#fff"), (255, 255, 255))
        self.assertEqual(cc.parse_hex("1F4E79"), (0x1F, 0x4E, 0x79))

    def test_parse_hex_rejeita_valor_invalido(self):
        with self.assertRaises(ValueError):
            cc.parse_hex("zzz")

    def test_preto_sobre_branco_tem_razao_21(self):
        self.assertAlmostEqual(cc.razao_contraste((0, 0, 0), (255, 255, 255)), 21.0, places=2)

    def test_mesma_cor_tem_razao_1(self):
        self.assertAlmostEqual(cc.razao_contraste((255, 255, 255), (255, 255, 255)), 1.0, places=6)

    def test_cinza_767676_passa_texto_e_777777_falha(self):
        self.assertGreaterEqual(cc.razao_contraste(cc.parse_hex("767676"), (255, 255, 255)), 4.5)
        self.assertLess(cc.razao_contraste(cc.parse_hex("777777"), (255, 255, 255)), 4.5)

    def test_main_retorna_zero_quando_todos_passam(self):
        codigo, _ = executar_em_silencio(cc.main, ["1F4E79:FFFFFF", "--uso", "texto"])
        self.assertEqual(codigo, 0)

    def test_main_retorna_um_quando_algum_falha(self):
        codigo, saida = executar_em_silencio(cc.main, ["777777:FFFFFF", "--uso", "texto"])
        self.assertEqual(codigo, 1)
        self.assertIn("FALHA", saida)

    def test_grafico_usa_minimo_3(self):
        # 777777 sobre branco tem cerca de 4,48:1: falha como texto, passa como elemento gráfico.
        codigo, _ = executar_em_silencio(cc.main, ["777777:FFFFFF", "--uso", "grafico"])
        self.assertEqual(codigo, 0)


class TestesNumeros(unittest.TestCase):
    def test_formatos_pt_br_e_en(self):
        self.assertEqual(cnc.parse_number("1.234,5"), (1234.5, False, 1))
        self.assertEqual(cnc.parse_number("1,234.5"), (1234.5, False, 1))
        self.assertEqual(cnc.parse_number("-3,2"), (-3.2, False, 1))
        self.assertEqual(cnc.parse_number("12,5%"), (12.5, True, 1))
        self.assertEqual(cnc.parse_number("1.234"), (1234.0, False, 0))

    def test_percentual_aceita_fracao_na_tabela(self):
        valores = [0.105]
        self.assertTrue(cnc.encontrado_na_tabela(10.5, True, 1, valores))

    def test_tolerancia_segue_casas_do_texto(self):
        self.assertTrue(cnc.encontrado_na_tabela(55, False, 0, [55.4]))
        self.assertFalse(cnc.encontrado_na_tabela(55.9, False, 1, [55.4]))

    def test_datas_e_anos_sao_ignorados(self):
        afirmacoes = cnc.extrair_afirmacoes("Em 2026-12-14 e 14/12/2026 a meta era 20.")
        self.assertEqual([a[1] for a in afirmacoes], ["20"])

    def test_main_aponta_numero_fora_da_tabela(self):
        with tempfile.TemporaryDirectory() as pasta:
            tabela = os.path.join(pasta, "dados.csv")
            texto = os.path.join(pasta, "texto.txt")
            with open(tabela, "w", encoding="utf-8") as fh:
                fh.write("categoria;valor\nA;10,5\nB;20\n")
            with open(texto, "w", encoding="utf-8") as fh:
                fh.write("A subiu 10,5% em 2026. B chegou a 20. C ficou em 37.\n")
            codigo, saida = executar_em_silencio(cnc.main, [tabela, texto])
        self.assertEqual(codigo, 1)
        self.assertIn("'37'", saida)
        self.assertNotIn("'20'", saida)
        self.assertIn("1 pendência", saida)

    def test_main_retorna_zero_sem_pendencias(self):
        with tempfile.TemporaryDirectory() as pasta:
            tabela = os.path.join(pasta, "dados.csv")
            texto = os.path.join(pasta, "texto.txt")
            with open(tabela, "w", encoding="utf-8") as fh:
                fh.write("categoria,valor\nA,10.5\nB,20\n")
            with open(texto, "w", encoding="utf-8") as fh:
                fh.write("A chegou a 10,5. B, a 20.\n")
            codigo, _ = executar_em_silencio(cnc.main, [tabela, texto])
        self.assertEqual(codigo, 0)

    def test_main_retorna_dois_para_arquivo_inexistente(self):
        codigo, _ = executar_em_silencio(cnc.main, ["inexistente.csv", "tambem-inexistente.txt"])
        self.assertEqual(codigo, 2)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__])
    resultado = unittest.TextTestRunner(verbosity=1).run(suite)
    sys.exit(0 if resultado.wasSuccessful() else 1)
