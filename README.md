## Sentiment-Economic Analysis: Convergent Cross Mapping

Analyze how economic indicators and public sentiment co-evolve in historical newspapers using a small, focused Python toolkit.

## What this is

This project helps researchers and students in digital humanities, history, and computational social science explore how economic conditions and public sentiment move together over time. It focuses on annual time series derived from historical newspaper text, such as sentiment scores and term frequencies for key political and economic concepts.

Under the hood, the toolkit uses Convergent Cross Mapping (CCM), a nonlinear method that can reveal directional relationships in time series that simple correlations miss. Instead of just asking whether sentiment and GDP are associated, you can ask whether changes in one series help predict changes in the other.

The repository includes a ready-to-run example script and a Jupyter notebook tutorial, so you can see the full workflow from raw time series to figures and narrative findings without building everything from scratch.

## Highlights

The toolkit provides an opinionated but lightweight path from preprocessed historical time series to CCM-based analysis, including publication-quality figures and a text report that summarizes the strongest relationships and key qualitative takeaways.

## Quick start

```bash
pip install "git+https://github.com/kylejones200/2025-sentiment_economic_analysis-dh.git"
```

```python
import logging
from sentiment_economic_analyzer import SentimentEconomicAnalyzer

logging.basicConfig(level=logging.INFO)
analyzer = SentimentEconomicAnalyzer()
data = analyzer.load_data()
topics = ["Democracy", "Economy", "Freedom", "Liberty"]
results = analyzer.analyze_ccm_relationships(topics)
report = analyzer.generate_summary_report(results)
print(report.splitlines()[0])
```

```bash
sentiment-ccm
```

## Examples

- Example script showing the full workflow: [`example_usage.py`](example_usage.py)  
- Walkthrough notebook for step-by-step exploration: [`notebooks/ccm_tutorial.ipynb`](notebooks/ccm_tutorial.ipynb)

## Project status

The project is research-grade and has been used for a specific historical sentiment study, but the public API is still small and may change as new use cases and datasets are added.

## Roadmap

Add clearer hooks for plugging in custom time-series data and topic sets. Expand the tutorial notebook with more interpretation guidance and robustness checks. Refine the reporting layer so it is easier to drop into papers and presentations.

## Contributing

Contributions are welcome; if you have an idea or change in mind, please open an issue first so we can discuss scope and fit.

## License

MIT License, see [`LICENSE`](LICENSE) for details.
