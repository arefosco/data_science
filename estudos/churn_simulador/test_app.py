"""Testes do simulador: dados agregados, extremos do controle e callback pelo servidor."""

import json

import pytest

import app as sim

N = sim.RESUMO["validacao"]
TOTAL = sim.RESUMO["cancelamentos_validacao"]


def test_divisao_e_proporcao():
    r = sim.RESUMO
    assert r["teste_reservado_nao_usado"] == 1761  # mesmo teste do notebook (25%, seed 42)
    assert r["treino_interno"] + r["validacao"] + r["teste_reservado_nao_usado"] == r["base_total"]
    assert abs(r["proporcao_churn_validacao"] - r["proporcao_churn_base"]) < 0.005


def test_so_agregados():
    assert list(sim.TAB.columns) == [
        "pct_contatos", "contatos", "estrategia", "cancelamentos_no_grupo",
        "cancelamentos_fora", "contatos_sem_cancelamento",
    ]
    assert len(sim.TAB) == 100 * 3


def test_contas_fecham_em_todas_as_linhas():
    t = sim.TAB
    assert ((t["contatos"] - (N * t["pct_contatos"] / 100).round()).abs() <= 0.5).all()
    assert ((t["cancelamentos_no_grupo"] + t["cancelamentos_fora"]) - TOTAL).abs().max() < 1e-3
    assert ((t["cancelamentos_no_grupo"] + t["contatos_sem_cancelamento"]) - t["contatos"]).abs().max() < 1e-3
    assert (t["cancelamentos_no_grupo"] <= t["contatos"].clip(upper=TOTAL) + 1e-9).all()


def test_aleatorio_e_proporcional():
    a = sim.TAB[sim.TAB["estrategia"] == sim.ALEATORIO]
    assert ((a["cancelamentos_no_grupo"] - a["contatos"] * TOTAL / N).abs() < 1e-3).all()


@pytest.mark.parametrize("pct", [1, 10, 100])
def test_extremos_e_inicial(pct):
    c = sim.cartoes(pct)
    assert c["contatos"] == round(N * pct / 100)
    assert c["no_grupo"] + c["fora"] == TOTAL
    if pct == 100:
        assert c["fora"] == 0 and c["no_grupo"] == TOTAL


def test_callback_muda_com_o_controle():
    r1, r10, r50, r100 = (sim.atualizar(p) for p in (1, 10, 50, 100))
    assert len({r[0] for r in (r1, r10, r50, r100)}) == 4  # nº de contatos muda
    assert r10[1] != r50[1]  # cancelamentos no grupo mudam
    x10 = list(r10[4].data[0].x)
    x50 = list(r50[4].data[0].x)
    assert x10 != x50  # gráfico muda
    assert len(r10[4].data[0].y) == 3  # três estratégias no mesmo gráfico


def test_callback_limita_valores_fora_da_faixa():
    assert sim.atualizar(0)[0] == sim.atualizar(1)[0]
    assert sim.atualizar(150)[0] == sim.atualizar(100)[0]
    assert sim.atualizar(None)[0] == sim.atualizar(10)[0]


def test_servidor_responde_e_callback_http():
    cli = sim.app.server.test_client()
    assert cli.get("/").status_code == 200
    corpo = {
        "output": "..k-contatos.children...k-no-grupo.children...k-fora.children...k-sem.children...grafico.figure..",
        "outputs": [{"id": i, "property": p} for i, p in [
            ("k-contatos", "children"), ("k-no-grupo", "children"), ("k-fora", "children"),
            ("k-sem", "children"), ("grafico", "figure")]],
        "inputs": [{"id": "limite", "property": "value", "value": 25}],
        "changedPropIds": ["limite.value"],
    }
    r = cli.post("/_dash-update-component", json=corpo)
    assert r.status_code == 200
    resp = json.loads(r.data)["response"]
    assert resp["k-contatos"]["children"] == sim.fmt(round(N * 0.25))
