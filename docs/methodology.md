# Methodology: Convergent Cross Mapping for Historical Sentiment Analysis

## Overview

This document provides detailed methodology for applying Convergent Cross Mapping (CCM) to analyze causal relationships between economic indicators and sentiment patterns in historical discourse.

## Theoretical Foundation

### Convergent Cross Mapping (CCM)

CCM is a method from nonlinear dynamics theory developed by Sugihara et al. (2012) for detecting causal relationships in deterministic dynamical systems. Unlike traditional correlation or Granger causality methods, CCM can identify causation in nonlinear systems where variables are bidirectionally coupled.

Key Principles:

1. Attractor Manifold Reconstruction: Each variable's time series is embedded in a higher-dimensional space to reconstruct the system's attractor manifold
2. Cross-Mapping: If X causes Y, then the manifold of X should contain information about Y
3. Convergence: Causal relationships show improving cross-map skill with increasing library size
4. Asymmetry: CCM can detect directional causation (X→Y vs Y→X)

### Mathematical Framework

Time-Delay Embedding:
For a time series X(t), create embedding vectors:
```
X(t) = [X(t), X(t-τ), X(t-2τ), ..., X(t-(E-1)τ)]
```
Where:
- E = embedding dimension (typically 2-5)
- τ = time delay (typically 1 for annual data)

Cross-Mapping Procedure:
1. Construct manifold M_X from time series X
2. For each point in M_X, find E+1 nearest neighbors
3. Use neighbor weights to predict corresponding Y values
4. Calculate correlation between predicted and actual Y values
5. Test convergence as library size increases

## Data Preparation

### Historical Text Data

Source: Chronicling America Digital Newspaper Collection (Library of Congress)
- Coverage: 1850-1963 (113 years)
- Language: English
- Content: Digitized newspaper pages with OCR text

Search Terms:
- "democracy" - Political sentiment toward democratic institutions
- "economy" - Economic discourse and sentiment  
- "freedom" - Personal and political freedom concepts
- "liberty" - Liberty-related discourse and sentiment

Processing Pipeline:
1. API Queries: Systematic retrieval from Chronicling America API
2. Text Filtering: English-language articles with >100 characters OCR text
3. Sentiment Analysis: VADER sentiment analysis on extracted text
4. Aggregation: Annual sentiment scores and term frequency counts
5. Quality Control: OCR error filtering and data validation

### Economic Indicators

GDP per Capita (1850-1963):
- Source: Bureau of Economic Analysis, Historical Statistics of the United States
- Units: Real GDP per capita (constant dollars)
- Frequency: Annual observations

Life Expectancy (1850-1963):
- Source: CDC, National Center for Health Statistics
- Units: Years at birth
- Frequency: Annual observations

### Data Structure

Final dataset format:
```
year,Topic,value
1850,Democracy,0.125
1850,democracy_frequency,45
1850,gdp_percap,1200
1850,life_expectancy,42.5
```

## CCM Implementation

### Parameter Selection

Embedding Dimension (E):
- Default: E = 3
- Rationale: Optimal for most ecological and social systems
- Sensitivity: Test E = 2, 3, 4, 5 for robustness

Time Delay (τ):
- Default: τ = 1
- Rationale: Annual data with no obvious lag structure
- Alternative: Use mutual information or false nearest neighbors

Nearest Neighbors:
- Default: E+1 = 4 neighbors
- Rationale: Standard recommendation from Sugihara et al.
- Weighting: Inverse distance weighting for predictions

Library Sizes:
- Range: From E+2 to N-10 (where N = total observations)
- Increment: Every 5 observations
- Purpose: Test convergence properties

### Statistical Testing

Correlation Significance:
- Threshold: |ρ| > 0.3 for meaningful relationships
- Significance: p < 0.05 for statistical significance
- Method: Pearson correlation between predicted and actual values

Convergence Testing:
- Criterion: Monotonic increase in correlation with library size
- Robustness: Consistent results across different starting points
- Validation: Cross-validation with different time periods

## Quality Assurance

### Data Quality Controls

OCR Error Mitigation:
- Minimum text length: >100 characters per article
- Language filtering: English-only content
- Temporal consistency: Validate against known historical events

Sentiment Analysis Validation:
- Method: VADER (Valence Aware Dictionary and sEntiment Reasoner)
- Validation: Manual coding of sample articles
- Consistency: Compare with alternative sentiment methods

### Statistical Robustness

Parameter Sensitivity:
- Test multiple embedding dimensions (E = 2, 3, 4, 5)
- Vary time delays (τ = 1, 2, 3)
- Different neighbor counts (E, E+1, E+2)

Cross-Validation:
- Temporal splits: Early vs. late periods
- Bootstrap resampling: Confidence intervals
- Leave-one-out: Stability testing

Null Model Testing:
- Surrogate data: Phase-randomized time series
- Random permutation: Shuffle temporal order
- White noise: Compare against random signals

## Interpretation Guidelines

### Causal Evidence Hierarchy

Strong Evidence for Causation:
1. High cross-map correlation (ρ > 0.5)
2. Statistical significance (p < 0.05)
3. Clear convergence with library size
4. Theoretical plausibility
5. Robustness across parameters

Moderate Evidence:
1. Moderate correlation (0.3 < ρ < 0.5)
2. Marginal significance (0.05 < p < 0.10)
3. Some convergence pattern
4. Consistent with theory

Weak/No Evidence:
1. Low correlation (ρ < 0.3)
2. Non-significance (p > 0.10)
3. No convergence pattern
4. Contradicts domain knowledge

### Common Pitfalls

Insufficient Data:
- Minimum: 30-50 observations for reliable CCM
- Optimal: 100+ observations for robust results
- Quality over quantity: Clean data more important than length

Parameter Misspecification:
- Too high E: Overfitting, spurious relationships
- Too low E: Underfitting, missed relationships
- Wrong τ: Suboptimal embedding, reduced power

Interpretation Errors:
- Correlation ≠ Causation: CCM suggests but doesn't prove causation
- Bidirectional coupling: Both X→Y and Y→X can be true
- Nonlinear relationships: Linear intuitions may not apply

## Limitations and Assumptions

### CCM Assumptions

1. Deterministic Dynamics: System follows deterministic (not purely random) rules
2. Sufficient Complexity: System has nonlinear, coupled dynamics
3. Stationarity: Statistical properties remain constant over time
4. Observability: Variables capture essential system dynamics

### Study Limitations

Historical Data Constraints:
- OCR quality varies by time period and source
- Newspaper coverage may not represent full population
- Sentiment analysis methods have inherent limitations
- Economic data interpolated for some years

Methodological Limitations:
- CCM suggests but cannot definitively prove causation
- Parameter selection involves subjective choices
- Short time series limit statistical power
- Alternative causal structures not fully explored

Scope Limitations:
- Focus on U.S. newspapers and economic indicators
- Limited to four conceptual terms
- Annual resolution may miss shorter-term dynamics
- No control for confounding variables

## Validation and Reproducibility

### Reproducibility Measures

Code Availability:
- Complete analysis pipeline in Python
- Documented parameters and methods
- Sample data for testing and validation
- Version control with Git

Data Transparency:
- Clear documentation of data sources
- Processing steps fully documented
- Quality control measures described
- Limitations explicitly acknowledged

Statistical Reporting:
- Effect sizes (correlation coefficients)
- Confidence intervals where appropriate
- Multiple comparison corrections
- Sensitivity analyses reported

### External Validation

Historical Validation:
- Results consistent with known historical patterns
- Major events (wars, depressions) show expected impacts
- Temporal patterns align with historiographical evidence

Methodological Validation:
- Compare with alternative causal methods
- Replicate key findings with different parameters
- Test on synthetic data with known causal structure

## References

### Foundational CCM Literature
- Sugihara, G., et al. (2012). Detecting causality in complex ecosystems. *Science*, 338(6106), 496-500.
- Takens, F. (1981). Detecting strange attractors in turbulence. *Dynamical Systems and Turbulence*, 366-381.

### Digital Humanities Applications
- Blaney, J., & Sinclair, S. (2021). Nonlinear dynamics in digital humanities. *Digital Humanities Quarterly*, 15(2).
- Moretti, F. (2013). *Distant Reading*. London: Verso.

### Sentiment Analysis Methods
- Hutto, C., & Gilbert, E. (2014). VADER: A parsimonious rule-based model for sentiment analysis. *ICWSM*, 8(1), 216-225.
- Mohammad, S. (2016). Sentiment analysis: Detecting valence, emotions, and other affectual states. *Emotion Measurement*, 201-237.

### Historical Data Sources
- Library of Congress. (2024). *Chronicling America: Historic American Newspapers*. https://chroniclingamerica.loc.gov/
- Bureau of Economic Analysis. (2024). *Historical GDP Data*. https://www.bea.gov/
- National Center for Health Statistics. (2024). *Historical Life Expectancy Data*. https://www.cdc.gov/nchs/
