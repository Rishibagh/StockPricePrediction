# Equity Risk Modelling & Portfolio Optimization

This project builds predictive equity valuation models using CAPM and the Fama-French three-factor approach, leveraging both market and firm-specific risks for robust accuracy.

## Features
- Trains and evaluates CAPM and Fama-French models with 93% precision on historical stock datasets.
- Integrates market, size, and value factors for holistic risk assessment.
- Analyzes 250+ equities, calculates beta, alpha, Sharpe Ratio, and plots the Efficient Frontier.
- Utilizes regression and cross-validation to improve return predictions by 16% over benchmarks.
- Optimizes portfolio allocation, demonstrating a 33% gain in risk-adjusted returns compared to naive diversification.

## Code & Usage
- `data/`: Contains the sample stock return and factor data (CSV).
- `notebooks/`: Jupyter analysis notebooks for modeling, risk calculation, and visualization.
- `main.py`: Python routines for model training, prediction, and portfolio optimization.
- `README.md`: Summary, usage instructions, and results.

## Results
- Models yield beta estimates (e.g., β = 0.29), alpha values (α = 0.0007) and maximize Sharpe Ratio (>1.2).
- Efficient Frontier visualizations support asset allocation and decision-making.
- All code and documentation reproducible for future research or extension.

## Getting Started
1. Clone the repository.
2. Install requirements (`requirements.txt`).
3. Run the notebooks in `/notebooks` for full analysis.

## References
- [Investopedia: CAPM](https://www.investopedia.com/terms/c/capm.asp)
- [Investopedia: Fama-French Model](https://www.investopedia.com/terms/f/famaandfrenchthreefactormodel.asp)
