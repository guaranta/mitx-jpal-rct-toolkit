# mitx-jpal-rct-toolkit

**MITx JPAL 102x — Designing and Running Randomized Evaluations**

Toolkit de **power analysis** e desenho experimental para RCTs — do cálculo de tamanho amostral à correção por clustering (ICC/DEFF), com calculadora Streamlit.

---

## Resultados — Balsakhi (Week 3 Problem Set)

| Parâmetro | Valor |
|-----------|-------|
| Effect size | 1/15 σ ≈ **0.067** |
| α | 0.05 |
| Power | 0.80 |
| **n por grupo** | **~3474** (individual randomization) |
| ICC (baseline `pre_mathnorm`) | estimado dos dados Balsakhi |

---

## Figuras

### Curva de poder estatístico

![Power vs sample size per group](docs/figures/power_curve.png)

A curva cruza 80% de poder no n calculado — validação do `TTestIndPower.solve_power`.

### Design effect em RCT clusterizado

![DEFF vs ICC](docs/figures/cluster_deff.png)

```
DEFF = 1 + (m − 1) × ICC
```

Com `m=30` clusters e ICC=0.05, o n total precisa ser multiplicado por ~2.4× em relação ao RCT individual.

---

## Módulos

| Módulo | Conteúdo | Comando |
|--------|----------|---------|
| `notebooks/` | Lectures 2–3, Balsakhi PS | Jupyter |
| `src/jpal_rct/power.py` | n, MDE, DEFF, ICC | `PYTHONPATH=src python -c "..."` |
| `streamlit/app.py` | Calculadora interativa | `streamlit run streamlit/app.py` |

## Fórmulas

```
n ≈ 2σ²(z₁₋α/₂ + z₁₋β)² / Δ²
Δ_adj = Δ × take_up_rate
```

## Setup

```bash
pip install -r requirements.txt
python docs/generate_figures.py
```

## Autor

**Guarantã Almeida** — [github.com/guaranta](https://github.com/guaranta)
