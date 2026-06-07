# mitx-jpal-rct-toolkit

**MITx JPAL 102x — Designing and Running Randomized Evaluations**

Toolkit de análise de poder estatístico e desenho experimental para RCTs, com calculadora interativa Streamlit.

| Módulo | Conteúdo | Comando |
|--------|----------|---------|
| `notebooks/` | Power theory, practical tips, Balsakhi problem set | Jupyter |
| `src/jpal_rct/power.py` | Sample size, MDE, cluster DEFF, ICC | `python -c "from jpal_rct.power import ..."` |
| `streamlit/app.py` | Calculadora interativa | `streamlit run streamlit/app.py` |
| `templates/data_management/` | Templates R (JPAL Week 9) | R Markdown |

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run streamlit/app.py
```

## Fórmulas

- **Sample size:** `n ≈ 2σ²(z₁₋α/₂ + z₁₋β)² / Δ²`
- **Cluster DEFF:** `1 + (m − 1) × ICC`
- **Take-up adjustment:** `Δ_adj = Δ × take_up_rate`

## Origem acadêmica

Baseado nos notebooks da **Week 3** (power analysis) e templates da **Week 9** (data management) do JPAL 102x (MicroMasters DEDP).

## Portfólio

- [Portfolio AI Engineer / CTO](https://portfolio-ai-cto-guaranta.netlify.app)
- [Conexão laboratório §08](docs/portfolio-link.md)

## Autor

**Guarantã Almeida** — [github.com/guaranta](https://github.com/guaranta)
