# mitx-jpal-rct-toolkit

**MITx JPAL 102x — Designing and Running Randomized Evaluations**

Toolkit de **power analysis** e desenho experimental para RCTs — do cálculo de tamanho amostral à correção por clustering (ICC/DEFF).

---

## Objetivos de estudo

O JPAL 102x ensina que um RCT mal dimensionado desperdiça recursos ou falha em detectar efeito real. Este repositório materializa a **Week 3** (power analysis) em código Python reutilizável: calcular n para efeito mínimo detectável, ajustar por take-up/compliance, e corrigir por randomização em cluster (escolas, vilarejos, filiais). O estudante deve sair capaz de responder: *"Quantas unidades preciso para detectar um aumento de 1/15 de desvio-padrão com 80% de poder?"* — e estender isso para **avaliação de impacto de features de IA**.

---

## Resultados — Balsakhi (Week 3)

| Parâmetro | Valor |
|-----------|-------|
| Effect size | 1/15 σ ≈ **0.067** |
| α | 0.05 |
| Power | 0.80 |
| **n por grupo** | **~3474** |
| ICC (baseline) | estimado de `balsakhi_baseline.xlsx` |

---

## Figuras e interpretação

### Curva de poder estatístico

![Power vs sample size per group](docs/figures/power_curve.png)

O eixo X é o tamanho amostral por grupo; o Y é a probabilidade de rejeitar H₀ quando o efeito real é d=0.067. A linha horizontal em 80% é o padrão da literatura; a linha vertical em ~3474 é o n calculado. **Abaixo de 3474**, você aceita risco elevado de "não detectar" um efeito que existe (erro tipo II). Em pilotos de IA, o equivalente é testar um modelo de recomendação com amostra insuficiente e concluir erroneamente que "não funciona".

### Design effect em RCT clusterizado

![DEFF vs ICC](docs/figures/cluster_deff.png)

Quando randomização ocorre por **clusters** (escolas, não alunos), observações dentro do mesmo cluster são correlacionadas (ICC > 0). A curva mostra que DEFF cresce linearmente com ICC: com m=30 alunos/escola e ICC=0.05, precisa-se de ~2.4× mais observações. No mercado, testar feature B2B por **empresa** (não por usuário) exige essa correção — senão o teste parece mais preciso do que realmente é.

---

## Módulos

| Módulo | Conteúdo | Comando |
|--------|----------|---------|
| `notebooks/` | Lectures 2–3, Balsakhi PS | Jupyter |
| `src/jpal_rct/power.py` | n, MDE, DEFF, ICC | `PYTHONPATH=src python ...` |
| `streamlit/app.py` | Calculadora interativa | `streamlit run streamlit/app.py` |

## Setup

```bash
pip install -r requirements.txt
python docs/generate_figures.py
```

---

## Aprendizados e aplicação no mercado

RCTs não são exclusivos de ONGs — toda **feature flag**, **prompt A/B** e **piloto de automação SOAR** é um experimento. Power analysis evita conclusões prematuras e justifica budget de rollout. ICC/DEFF é crítico em testes B2B (randomização por conta, não por usuário). Para AI Engineer/CTO avaliando "o motor de inferência melhorou KPI X?", este toolkit fornece o rigor do MicroMasters DEDP aplicado a **product analytics e impact evaluation** — a diferença entre opinião e evidência.

---

## Autor

**Guarantã Almeida** — [github.com/guaranta](https://github.com/guaranta)
