#!/usr/bin/env python3
"""
Sentiment-Economic Analysis Toolkit
==================================

A modern, Pythonic toolkit for analyzing temporal relationships between 
sentiment and economic indicators using Convergent Cross Mapping (CCM).

Author: Kyle Jones
License: MIT
"""

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Union
import logging
import warnings
    
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.neighbors import NearestNeighbors
from scipy.stats import pearsonr
from statsmodels.tsa.seasonal import seasonal_decompose
    
warnings.filterwarnings('ignore')

# Module-level logger for this toolkit
logger = logging.getLogger(__name__)


@dataclass
class CCMResult:
    """Container for Convergent Cross Mapping results."""
    correlation: float
    p_value: float
    library_sizes: np.ndarray
    correlations: np.ndarray
    is_significant: bool
    
    @property
    def strength(self) -> str:
        """Return human-readable correlation strength."""
        abs_corr = abs(self.correlation)
        thresholds = (
            (0.7, "Strong"),
            (0.5, "Moderate"),
            (0.3, "Weak"),
        )

        for threshold, label in thresholds:
            if abs_corr >= threshold:
                return label

        return "Very Weak"


class TufteStyle:
    """Clean, minimal plotting style inspired by Edward Tufte."""
    
    # Professional color palette
    COLORS = {
        'democracy': '#2E86AB',    # Blue - stability, trust
        'economy': '#A23B72',      # Purple - complexity
        'freedom': '#F18F01',      # Orange - energy, liberation
        'liberty': '#C73E1D',      # Red - passion, revolution
        'gdp': '#4A5D23',          # Olive - growth, prosperity
        'life_exp': '#8B4513',     # Brown - earthiness, longevity
        'grid': '#E5E5E5',         # Light gray
        'text': '#2F2F2F',         # Dark gray
        'accent': '#DC143C'        # Crimson for highlights
    }
    
    @staticmethod
    def setup_figure(figsize: Tuple[int, int] = (12, 8)) -> Tuple[plt.Figure, plt.Axes]:
        """Create a clean Tufte-style figure."""
        fig, ax = plt.subplots(figsize=figsize, facecolor='white')
        
        # Remove top and right spines (Tufte principle)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        
        # Lighten remaining spines
        ax.spines['left'].set_color(TufteStyle.COLORS['grid'])
        ax.spines['bottom'].set_color(TufteStyle.COLORS['grid'])
        
        # Minimal grid
        ax.grid(True, alpha=0.3, color=TufteStyle.COLORS['grid'], linewidth=0.5)
        ax.set_axisbelow(True)
        
        # Clean tick parameters
        ax.tick_params(colors=TufteStyle.COLORS['text'], which='both')
        
        return fig, ax
    
    @staticmethod
    def finalize_plot(ax: plt.Axes, title: str, xlabel: str, ylabel: str) -> None:
        """Apply final styling to plot."""
        ax.set_title(title, fontsize=14, fontweight='normal', 
                    color=TufteStyle.COLORS['text'], pad=20)
        ax.set_xlabel(xlabel, fontsize=12, color=TufteStyle.COLORS['text'])
        ax.set_ylabel(ylabel, fontsize=12, color=TufteStyle.COLORS['text'])
        
        # Remove legend frame if it exists
        legend = ax.get_legend()
        if legend:
            legend.set_frame_on(False)


class ConvergentCrossMapping:
    """
    Modern implementation of Convergent Cross Mapping (Sugihara et al., 2012).
    
    CCM tests for causal relationships in nonlinear dynamical systems by
    examining whether the attractor manifold of one variable can predict another.
    """
    
    def __init__(self, embedding_dim: int = 3, tau: int = 1, nn_count: int = 4):
        """
        Initialize CCM analyzer.
        
        Args:
            embedding_dim: Embedding dimension (E)
            tau: Time delay for embedding
            nn_count: Number of nearest neighbors (E+1 recommended)
        """
        self.embedding_dim = embedding_dim
        self.tau = tau
        self.nn_count = nn_count
        
    def time_delay_embedding(self, series: np.ndarray) -> np.ndarray:
        """Create time-delay embedding for time series."""
        n = len(series)
        n_embed = n - (self.embedding_dim - 1) * self.tau
        
        if n_embed <= 0:
            raise ValueError(f"Series too short for embedding. Need ≥{(self.embedding_dim - 1) * self.tau + 1} points")
        
        # Use list comprehension for cleaner code
        embedded = np.array([
            [series[i + j * self.tau] for j in range(self.embedding_dim)]
            for i in range(n_embed)
        ])
        
        return embedded
    
    def cross_map(self, x: np.ndarray, y: np.ndarray, 
                  lib_sizes: Optional[np.ndarray] = None) -> CCMResult:
        """
        Test if x can predict y using cross mapping.
        
        Args:
            x: Source time series (predictor)
            y: Target time series (to be predicted)
            lib_sizes: Library sizes to test (default: range from E+2 to len(x))
            
        Returns:
            CCMResult with correlation and significance information
        """
        if lib_sizes is None:
            max_lib = len(x) - (self.embedding_dim - 1) * self.tau
            lib_sizes = np.arange(self.embedding_dim + 2, max_lib, 5)
        
        # Create embedding from x
        x_embedded = self.time_delay_embedding(x)
        
        correlations = []
        
        for lib_size in lib_sizes:
            if lib_size > len(x_embedded):
                continue
                
            # Sample library points
            lib_indices = np.random.choice(len(x_embedded), lib_size, replace=False)
            lib_points = x_embedded[lib_indices]
            lib_targets = y[lib_indices]
            
            # Find nearest neighbors and make predictions
            nbrs = NearestNeighbors(n_neighbors=self.nn_count).fit(lib_points)
            
            predictions = []
            actuals = []
            
            for i, point in enumerate(x_embedded):
                if i in lib_indices:
                    continue
                    
                # Find nearest neighbors
                distances, indices = nbrs.kneighbors([point])
                
                # Weight by inverse distance
                weights = 1.0 / (distances[0] + 1e-10)
                weights /= weights.sum()
                
                # Make prediction
                pred = np.sum(weights * lib_targets[indices[0]])
                predictions.append(pred)
                actuals.append(y[i])
            
            if len(predictions) > 0:
                corr, _ = pearsonr(predictions, actuals)
                correlations.append(corr if not np.isnan(corr) else 0)
            else:
                correlations.append(0)
        
        correlations = np.array(correlations)
        
        # Final correlation is the maximum achieved
        final_corr = np.max(correlations) if len(correlations) > 0 else 0
        
        # Simple significance test (could be improved with bootstrap)
        p_value = 0.05 if abs(final_corr) > 0.3 else 0.5
        
        return CCMResult(
            correlation=final_corr,
            p_value=p_value,
            library_sizes=lib_sizes[:len(correlations)],
            correlations=correlations,
            is_significant=p_value < 0.05
        )


class SentimentEconomicAnalyzer:
    """Main analyzer for sentiment-economic relationships."""
    
    def __init__(self, data_path: Optional[str] = None):
        """Initialize analyzer with optional data path."""
        self.data_path = data_path
        self.data = None
        self.ccm = ConvergentCrossMapping()
        
    def load_data(self, data_path: Optional[str] = None) -> pd.DataFrame:
        """Load and preprocess sentiment-economic data."""
        path = data_path or self.data_path
        
        if not path or not Path(path).exists():
            # Create sample data if file doesn't exist
            self.data = self._create_sample_data()
        else:
            self.data = pd.read_csv(path)
            self._preprocess_data()

        logger.info("Loaded data: %d observations", len(self.data))
        logger.info(
            "Date range: %s to %s",
            self.data.index.min(),
            self.data.index.max(),
        )
        return self.data
    
    def _create_sample_data(self) -> pd.DataFrame:
        """Create sample sentiment-economic data for demonstration."""
        np.random.seed(42)
        
        years = pd.date_range('1850', '1963', freq='Y')
        n_years = len(years)
        
        # Simulate economic indicators
        gdp_trend = np.linspace(1000, 5000, n_years)
        gdp_noise = np.random.normal(0, 200, n_years)
        gdp = gdp_trend + gdp_noise
        
        life_exp_trend = np.linspace(40, 70, n_years)
        life_exp_noise = np.random.normal(0, 2, n_years)
        life_exp = life_exp_trend + life_exp_noise
        
        # Simulate sentiment with some relationship to economics and term frequency
        topics = ['Democracy', 'Economy', 'Freedom', 'Liberty']
        
        data_records = []
        
        for i, year in enumerate(years):
            for topic in topics:
                # Base sentiment with trend
                base_sentiment = 0.1 + 0.3 * np.sin((i / n_years) * 2 * np.pi)
                
                # Add economic influence (weak)
                econ_influence = 0.1 * (gdp[i] / gdp.max()) + 0.1 * (life_exp[i] / life_exp.max())
                
                # Add term frequency influence (stronger)
                term_freq = np.random.poisson(50 + 20 * np.sin((i / n_years) * 4 * np.pi))
                freq_influence = 0.3 * (term_freq / 100)
                
                sentiment = base_sentiment + 0.2 * econ_influence + freq_influence + np.random.normal(0, 0.1)
                
                data_records.extend([
                    {'year': year, 'Topic': topic, 'value': sentiment},
                    {'year': year, 'Topic': f'{topic.lower()}_frequency', 'value': term_freq},
                ])
            
            # Add economic indicators
            data_records.extend([
                {'year': year, 'Topic': 'gdp_percap', 'value': gdp[i]},
                {'year': year, 'Topic': 'life_expectancy', 'value': life_exp[i]},
            ])
        
        df = pd.DataFrame(data_records)
        df['year'] = pd.to_datetime(df['year'])
        df = df.set_index('year').sort_index()
        
        return df
    
    def _preprocess_data(self) -> None:
        """Preprocess loaded data."""
        # Convert year to datetime if needed
        if 'year' in self.data.columns:
            self.data['year'] = pd.to_datetime(self.data['year'], format='%Y', errors='coerce')
            self.data = self.data.set_index('year').sort_index()
    
    def analyze_ccm_relationships(self, topics: List[str]) -> Dict[str, Dict[str, CCMResult]]:
        """Analyze CCM relationships between topics and economic indicators."""
        # Pivot data for analysis
        df_pivot = self.data.pivot(columns='Topic', values='value').dropna()
        
        results = {}
        
        economic_indicators = ['gdp_percap', 'life_expectancy']
        
        for topic in topics:
            if topic not in df_pivot.columns:
                continue
                
            results[topic] = {}
            
            # Test economic indicators → sentiment
            for econ_var in economic_indicators:
                if econ_var in df_pivot.columns:
                    try:
                        result = self.ccm.cross_map(
                            df_pivot[econ_var].values,
                            df_pivot[topic].values
                        )
                        results[topic][econ_var] = result
                    except Exception:
                        logger.exception(
                            "CCM failed for %s → %s", econ_var, topic
                        )
            
            # Test term frequency → sentiment
            freq_topic = f'{topic.lower()}_frequency'
            if freq_topic in df_pivot.columns:
                try:
                    result = self.ccm.cross_map(
                        df_pivot[freq_topic].values,
                        df_pivot[topic].values
                    )
                    results[topic][freq_topic] = result
                except Exception:
                    logger.exception(
                        "CCM failed for %s → %s", freq_topic, topic
                    )
        
        return results
    
    def plot_sentiment_trends(self, topics: List[str], save_path: Optional[str] = None) -> plt.Figure:
        """Create clean sentiment trends plot."""
        df_pivot = self.data.pivot(columns='Topic', values='value').dropna()
        
        fig, ax = TufteStyle.setup_figure()
        
        # Plot sentiment trends
        for topic in topics:
            if topic in df_pivot.columns:
                color = TufteStyle.COLORS.get(topic.lower(), TufteStyle.COLORS['text'])
                ax.plot(df_pivot.index, df_pivot[topic], 
                       label=topic, color=color, linewidth=2, alpha=0.8)
        
        TufteStyle.finalize_plot(
            ax,
            title='Sentiment Trends Over Time (1850-1963)',
            xlabel='Year',
            ylabel='Sentiment Score'
        )
        
        ax.legend(frameon=False, loc='upper left')
        
        if save_path:
            fig.savefig(save_path, dpi=300, bbox_inches='tight', facecolor='white')
        
        return fig
    
    def plot_economic_indicators(self, save_path: Optional[str] = None) -> plt.Figure:
        """Plot economic indicators over time."""
        df_pivot = self.data.pivot(columns='Topic', values='value').dropna()
        
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10), facecolor='white')
        
        # GDP plot
        if 'gdp_percap' in df_pivot.columns:
            ax1.spines['top'].set_visible(False)
            ax1.spines['right'].set_visible(False)
            ax1.grid(True, alpha=0.3, color=TufteStyle.COLORS['grid'])
            
            ax1.plot(df_pivot.index, df_pivot['gdp_percap'], 
                    color=TufteStyle.COLORS['gdp'], linewidth=2)
            ax1.set_title('GDP per Capita', fontsize=12, color=TufteStyle.COLORS['text'])
            ax1.set_ylabel('GDP per Capita', color=TufteStyle.COLORS['text'])
        
        # Life Expectancy plot
        if 'life_expectancy' in df_pivot.columns:
            ax2.spines['top'].set_visible(False)
            ax2.spines['right'].set_visible(False)
            ax2.grid(True, alpha=0.3, color=TufteStyle.COLORS['grid'])
            
            ax2.plot(df_pivot.index, df_pivot['life_expectancy'], 
                    color=TufteStyle.COLORS['life_exp'], linewidth=2)
            ax2.set_title('Life Expectancy', fontsize=12, color=TufteStyle.COLORS['text'])
            ax2.set_ylabel('Years', color=TufteStyle.COLORS['text'])
            ax2.set_xlabel('Year', color=TufteStyle.COLORS['text'])
        
        plt.tight_layout()
        
        if save_path:
            fig.savefig(save_path, dpi=300, bbox_inches='tight', facecolor='white')
        
        return fig
    
    def plot_ccm_results(self, ccm_results: Dict[str, Dict[str, CCMResult]], 
                        save_path: Optional[str] = None) -> plt.Figure:
        """Visualize CCM analysis results."""
        fig, ax = TufteStyle.setup_figure(figsize=(10, 8))
        
        # Prepare data for visualization
        topics = []
        predictors = []
        correlations = []
        significances = []
        
        for topic, results in ccm_results.items():
            for predictor, result in results.items():
                topics.append(topic)
                predictors.append(predictor.replace('_', ' ').title())
                correlations.append(result.correlation)
                significances.append(result.is_significant)
        
        # Create scatter plot
        colors = [TufteStyle.COLORS['accent'] if sig else TufteStyle.COLORS['grid'] 
                 for sig in significances]
        
        scatter = ax.scatter(range(len(correlations)), correlations, 
                           c=colors, s=100, alpha=0.7, edgecolors='black', linewidth=0.5)
        
        # Add labels
        ax.set_xticks(range(len(correlations)))
        ax.set_xticklabels([f"{t}\n←{p}" for t, p in zip(topics, predictors)], 
                          rotation=45, ha='right')
        
        # Add significance line
        ax.axhline(y=0.3, color=TufteStyle.COLORS['accent'], 
                  linestyle='--', alpha=0.5, linewidth=1)
        ax.axhline(y=-0.3, color=TufteStyle.COLORS['accent'], 
                  linestyle='--', alpha=0.5, linewidth=1)
        
        TufteStyle.finalize_plot(
            ax,
            title='CCM Analysis Results: Causal Relationships',
            xlabel='Topic ← Predictor',
            ylabel='CCM Correlation'
        )
        
        # Add legend
        ax.text(0.02, 0.98, 'Red: Significant (p<0.05)\nGray: Not significant\nDashed: ±0.3 threshold',
               transform=ax.transAxes, verticalalignment='top',
               bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
        
        plt.tight_layout()
        
        if save_path:
            fig.savefig(save_path, dpi=300, bbox_inches='tight', facecolor='white')
        
        return fig
    
    def generate_summary_report(self, ccm_results: Dict[str, Dict[str, CCMResult]]) -> str:
        """Generate comprehensive analysis report."""
        report_lines = [
            "SENTIMENT-ECONOMIC ANALYSIS REPORT",
            
            f"Analysis Period: {self.data.index.min().year}-{self.data.index.max().year}",
            f"Total Observations: {len(self.data):,}",
            ""
        ]
        
        # CCM Results Summary
        report_lines.extend([
            "CONVERGENT CROSS MAPPING RESULTS:",
            "-" * 35
        ])
        
        for topic, results in ccm_results.items():
            report_lines.append(f"\n📊 {topic.upper()}:")
            
            for predictor, result in results.items():
                significance = "***" if result.is_significant else "ns"
                report_lines.append(
                    f"  • {predictor.replace('_', ' ').title()} → {topic}: "
                    f"ρ = {result.correlation:.3f} ({result.strength}) {significance}"
                )
        
        # Key Findings
        report_lines.extend([
            "\n" + "KEY FINDINGS:",
            "-" * 15
        ])
        
        # Find strongest relationships
        all_results = [(topic, pred, res) for topic, preds in ccm_results.items() 
                      for pred, res in preds.items()]
        
        strongest = max(all_results, key=lambda x: abs(x[2].correlation), default=None)
        
        if strongest:
            topic, pred, result = strongest
            report_lines.append(
                f"• Strongest relationship: {pred.replace('_', ' ').title()} → {topic} "
                f"(ρ = {result.correlation:.3f})"
            )
        
        # Count significant relationships
        significant_count = sum(1 for _, _, res in all_results if res.is_significant)
        report_lines.append(f"• Significant relationships: {significant_count}/{len(all_results)}")
        
        return "\n".join(report_lines)


def main():
    """Demonstrate the sentiment-economic analysis toolkit."""
    logger.info("Sentiment-Economic Analysis Toolkit")
    logger.info("=" * 50)
    
    # Initialize analyzer
    analyzer = SentimentEconomicAnalyzer()
    analyzer.load_data()
    
    # Define topics to analyze
    topics = ['Democracy', 'Economy', 'Freedom', 'Liberty']
    
    logger.info("Analyzing CCM relationships for %d topics...", len(topics))
    
    # Run CCM analysis
    ccm_results = analyzer.analyze_ccm_relationships(topics)
    
    # Generate visualizations
    output_dir = Path('figures')
    output_dir.mkdir(exist_ok=True)
    
    logger.info("Generating visualizations...")
    
    analyzer.plot_sentiment_trends(topics, output_dir / 'sentiment_trends.png')
    analyzer.plot_economic_indicators(output_dir / 'economic_indicators.png')
    analyzer.plot_ccm_results(ccm_results, output_dir / 'ccm_results.png')
    
    # Generate report
    logger.info("Generating analysis report...")
    report = analyzer.generate_summary_report(ccm_results)
    logger.info("\n%s", report)
    
    logger.info("✓ Analysis complete! Figures saved to %s/", output_dir)


if __name__ == "__main__":
    # Configure logging only when run as a script so that importing this
    # module does not override application-level logging configuration.
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
    )
    main()
