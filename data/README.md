# Data Directory

## Historical Sentiment Data (1850-1963)

This project analyzes sentiment patterns in historical American newspapers using the Chronicling America digital collection.

### Data Sources

1. Chronicling America Newspaper Archives
   - Source: Library of Congress Digital Collections
   - URL: https://chroniclingamerica.loc.gov/
   - Coverage: 1850-1963
   - Language: English
   - Content: Digitized newspaper pages with OCR text

2. Economic Indicators
   - GDP per capita (1850-1963)
   - Life Expectancy data (1850-1963)
   - Sources: Bureau of Economic Analysis, CDC, Historical Statistics

### Data Collection Process

Search Terms Analyzed:
- "democracy" - Political sentiment toward democratic institutions
- "economy" - Economic discourse and sentiment
- "freedom" - Concepts of personal and political freedom
- "liberty" - Liberty-related discourse and sentiment

Methodology:
1. API Queries: Systematic queries to Chronicling America API
2. Text Filtering: English-language articles with >100 characters OCR text
3. Sentiment Analysis: VADER sentiment analysis on extracted text
4. Aggregation: Annual sentiment scores and term frequency counts
5. Quality Control: OCR error filtering and data validation

### Data Format

The analysis expects data in the following format:

```csv
year,Topic,value
1850,Democracy,0.125
1850,democracy_frequency,45
1850,gdp_percap,1200
1850,life_expectancy,42.5
...
```

Columns:
- `year`: Year of observation (datetime)
- `Topic`: Variable name (sentiment topics, frequencies, economic indicators)
- `value`: Measured value (sentiment score, count, or economic metric)

### Sample Data Generation

If the original data is not available, the toolkit can generate realistic sample data:

```python
from src.sentiment_economic_analyzer import SentimentEconomicAnalyzer

analyzer = SentimentEconomicAnalyzer()
sample_data = analyzer.load_data()  # Creates sample data if file missing
```

### Data Privacy & Ethics

- Public Domain: All newspaper content is in the public domain
- Historical Context: Analysis respects historical context and limitations
- OCR Limitations: Acknowledges OCR quality variations across time periods
- Aggregation: Individual articles are aggregated to annual statistics
- Reproducibility: Methods documented for replication and validation

### Data Availability Statement

The processed sentiment data and economic indicators used in this analysis are available upon request. Raw newspaper text cannot be redistributed due to size constraints, but the Chronicling America API provides programmatic access to the original sources.

For Reproducibility:
1. Raw data collection scripts are included in the repository
2. Processing methodology is fully documented
3. Sample data generation ensures code functionality
4. All analysis parameters are configurable and documented

### File Size Notes

- Raw Data: ~500MB (newspaper text and metadata)
- Processed Data: ~2MB (annual aggregated statistics)
- Sample Data: ~100KB (demonstration dataset)

The repository includes sample data for demonstration and testing purposes. Full historical data can be regenerated using the provided collection scripts and the Chronicling America API.
