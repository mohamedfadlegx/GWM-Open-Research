# GWM Open Research — v0.1.0
Open science for reliable financial intelligence.

An early-stage independent research project led by Mohamed Fadl, studying statistical validation under temporal dependence. This public research is separate from any proprietary trading system. No market data, trading signals, credentials or execution code are included.

## First study
Exploratory Monte Carlo screens investigate serial dependence, overlapping windows and volatility changes. Gaussian loss differences are proxies, not actual Brier losses. No method is certified for financial inference and no investment recommendation is provided.

## Reproduce
Install dependencies with `pip install -r requirements.txt`. Run the baseline experiment from its own directory with `python simulate.py`. Fixed seeds support replication. Scripts overwrite local results.csv.

## Limitations
Shared bootstrap/sign draws make binomial intervals conditional, not simultaneous. Small-sample HAC inference is not validated. Independent review is pending. See ROADMAP.md and CONTRIBUTING.md. This is an early research release candidate, not evidence of profitability.

## Archived results and verification status
The committed rejection_counts.csv files contain archived exploratory counts. The committed results.csv files add pointwise 95% Wilson intervals to those counts; the simulation scripts instead calculate exact Clopper–Pearson intervals. These are distinct artifacts. Exact reproduction of the archived counts from the published scripts has not been independently verified. Run simulations in a separate working copy to avoid overwriting archived results. The integrity tests check archived table consistency, not statistical validity or reproduction. No method has been approved.
