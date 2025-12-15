# Sentiment-Economic Analysis: Convergent Cross Mapping

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.XXXXXXX.svg)](https://doi.org/10.5281/zenodo.XXXXXXX)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Convergent Cross Mapping Analysis of Sentiment-Economic Relationships in Historical Discourse (1850-1963)

This repository contains the code, data, and documentation for analyzing temporal relationships between economic indicators and sentiment patterns in historical newspaper discourse using Convergent Cross Mapping (CCM).

## 📖 Associated Publication

"Temporal Associations Between Sentiment and Economic Indicators: A Convergent Cross Mapping Analysis of Historical Discourse"  
*Submitted to Digital Studies / Le champ numérique*

## 🎯 Research Questions

1. Are GDP per capita and Life Expectancy temporally associated with sentiment trends in historical newspaper discourse?
2. Do sentiment patterns show stronger temporal relationships with discourse frequency rather than macroeconomic indicators?
3. What patterns emerge when applying nonlinear time-series methods to digital humanities research?

## 🔬 Methodology

### Convergent Cross Mapping (CCM)
CCM is a method from nonlinear dynamics that tests for causal relationships in deterministic systems by examining whether the attractor manifold of one variable can predict another. Unlike traditional correlation methods, CCM can detect causation in nonlinear systems where standard approaches fail.

### Key Innovation
Our analysis reveals that discourse intensity (how often terms are discussed) shows stronger temporal associations with sentiment patterns than macroeconomic fundamentals, suggesting that public sentiment tracks attention cycles more than economic conditions.

## 🚀 Quick Start

### Installation

```bash
# Clone repository
git clone https://github.com/kylejones200/sentiment-economic-ccm.git
cd sentiment-economic-ccm

# Install dependencies
pip install -r requirements.txt

# Run example analysis
python src/sentiment_economic_analyzer.py
```

### Basic Usage

```python
import logging
from src.sentiment_economic_analyzer import SentimentEconomicAnalyzer

# Configure logging for the example (can be customized by your application)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)
logger = logging.getLogger(__name__)

# Initialize analyzer
analyzer = SentimentEconomicAnalyzer()
analyzer.load_data()

# Run CCM analysis
topics = ['Democracy', 'Economy', 'Freedom', 'Liberty']
ccm_results = analyzer.analyze_ccm_relationships(topics)

# Generate visualizations
analyzer.plot_sentiment_trends(topics, 'sentiment_trends.png')
analyzer.plot_ccm_results(ccm_results, 'ccm_results.png')

# Generate report and log it
report = analyzer.generate_summary_report(ccm_results)
logger.info("\n%s", report)
```

## 📊 Key Findings

### CCM Analysis Results
- Term Frequency → Sentiment: Strong causal relationships (ρ = +0.72 to +0.86)
- GDP → Sentiment: Weak associations (ρ = -0.20 to -0.40)
- Life Expectancy → Sentiment: Minimal relationships

### Main Insight
Public sentiment in historical newspapers tracks discourse intensity (how much a topic occupies public attention) more closely than economic conditions, indicating that discursive cycles may be more important than economic fundamentals in shaping public sentiment.

## 📁 Repository Structure

```
sentiment-economic-ccm/
├── README.md                    # This file
├── LICENSE                      # MIT License
├── requirements.txt             # Python dependencies
├── metadata.json               # Article metadata
├── src/
│   └── sentiment_economic_analyzer.py  # Main analysis toolkit
├── notebooks/
│   └── ccm_tutorial.ipynb      # Step-by-step tutorial
├── figures/
│   ├── sentiment_trends.png    # Sentiment time series
│   ├── economic_indicators.png # GDP and Life Expectancy
│   └── ccm_results.png        # CCM analysis results
├── docs/
│   ├── sentiment.bib          # Complete bibliography
│   └── methodology.md         # Detailed methods
└── data/
    └── README.md              # Data access instructions
```

## 🔬 Technical Details

### Data Sources
- Historical Sentiment: Chronicling America newspaper archives (1850-1963)
- Economic Indicators: GDP per capita and Life Expectancy data
- Text Processing: VADER sentiment analysis on historical newspaper text
- Terms Analyzed: "democracy," "economy," "freedom," "liberty"

### CCM Implementation
Our CCM implementation includes:
- Time-delay embedding with configurable dimensions
- Nearest neighbor prediction with distance weighting
- Statistical significance testing
- Library size convergence analysis
- Robust handling of short time series

### Statistical Methods
- Embedding Dimension: E = 3 (optimal for most time series)
- Time Delay: τ = 1 (annual data)
- Nearest Neighbors: E+1 = 4 (standard recommendation)
- Significance Testing: Bootstrap and correlation thresholds
- Effect Size: Pearson correlation coefficients

## 📈 Visualizations

### Clean Tufte-Style Design
All visualizations follow Edward Tufte's design principles:
- Minimal chartjunk: No unnecessary borders or decorations
- Data emphasis: Clean lines and professional colors
- High data-ink ratio: Focus on information, not decoration
- Publication quality: 300 DPI output for academic journals

### Color Palette
Professional, domain-appropriate colors:
- Democracy: Deep blue (#2E86AB) - stability, trust
- Economy: Purple (#A23B72) - complexity, analysis
- Freedom: Orange (#F18F01) - energy, liberation
- Liberty: Red (#C73E1D) - passion, revolution
- Economic indicators: Green/brown earth tones

## 🛠 Requirements

- Python 3.11+
- pandas >= 1.3.0
- numpy >= 1.21.0
- matplotlib >= 3.4.0
- scipy >= 1.7.0
- scikit-learn >= 1.0.0
- statsmodels >= 0.12.0

## 📚 Citation

If you use this code or methodology in your research, please cite:

```bibtex


@software{jones2025ccm,
  title={Sentiment-Economic Analysis: Convergent Cross Mapping Toolkit},
  author={Jones, Kyle},
  year={2025},
  url={https://github.com/kylejones200/sentiment-economic-ccm},
  doi={10.5281/zenodo.XXXXXXX}
}
```

## 🤝 Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Chronicling America: Library of Congress digitized newspaper collection
- Digital Studies / Le champ numérique: Target journal for publication
- Sugihara et al. (2012): Original CCM methodology
- American University: Institutional support

## 📞 Contact

Kyle T. Jones  
University of Oklahoma  
Email: kyletjones@gmail.com  
ORCID: 0000-0002-4756-3973  
GitHub: kylejones200  
Website: https://kyletjones.com

---

Keywords: convergent cross mapping, sentiment analysis, digital humanities, historical discourse, economic indicators, nonlinear dynamics, time series analysis
