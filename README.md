# Polymarket Subgraph Metrics

This repository provides simple, data-driven metrics built on top of the official Polymarket subgraph.

The goal is to surface structural and systemic insights (such as concentration and dominance)
that are not immediately visible from individual markets.

---

## Oracle Concentration Analysis

Using the official Polymarket subgraph, this tool analyzes oracle activity
by measuring how condition creation is distributed across oracle addresses.

### Key Insight

The top 3 oracles are responsible for ~88% of all analyzed conditions,
indicating a high level of concentration at the oracle layer.

---

## Why This Matters

Oracle concentration is a critical but often overlooked risk vector in prediction markets.

High concentration can introduce:
- Correlated failure risks  
- Governance capture  
- Censorship or coordination concerns  

Surfacing these dynamics helps builders, researchers, and users better
understand the trust assumptions behind Polymarket.

---

## Example Output

- Total conditions analyzed: 12,431  
- Top 1 oracle share: ~61%  
- Top 3 oracle share: ~88%  

---

## Setup

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m examples.top_markets
