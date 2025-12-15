#!/usr/bin/env python3
"""
Example Usage: Sentiment-Economic CCM Analysis
=============================================

Demonstrates the sentiment-economic analysis toolkit with clean, Pythonic code.
Shows how to analyze causal relationships between economic indicators and 
sentiment using Convergent Cross Mapping.
"""

from pathlib import Path
import sys
import logging

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from sentiment_economic_analyzer import SentimentEconomicAnalyzer, TufteStyle

# Module-level logger
logger = logging.getLogger(__name__)


def demonstrate_basic_analysis():
    """Show basic CCM analysis workflow."""
    logger.info("Sentiment-Economic CCM Analysis - Demo")
    
    # Initialize analyzer (will create sample data if no file found)
    analyzer = SentimentEconomicAnalyzer()
    analyzer.load_data()
    
    # Define topics to analyze
    topics = ['Democracy', 'Economy', 'Freedom', 'Liberty']
    
    # Run CCM analysis
    logger.info("Running CCM analysis for %d topics", len(topics))
    ccm_results = analyzer.analyze_ccm_relationships(topics)
    
    # Display results using modern string formatting
    logger.info("CCM results summary")
    
    for topic, results in ccm_results.items():
        if not results:  # Skip if no results
            continue
            
        logger.info("Topic %s:", topic.upper())
        
        for predictor, result in results.items():
            significance = "***" if result.is_significant else "ns"

            logger.info(
                "Predictor %s for topic %s:",
                predictor.replace('_', ' ').title(),
                topic,
            )
            logger.info(
                "    correlation=%.3f, strength=%s, significance=%s",
                result.correlation,
                result.strength,
                significance,
            )
    
    return analyzer, ccm_results


def demonstrate_visualizations(analyzer, ccm_results, output_dir: Path = Path('demo_figures')):
    """Show visualization capabilities with Tufte-style plots."""
    output_dir.mkdir(exist_ok=True)
    
    logger.info("Generating visualizations in %s/", output_dir)
    
    topics = ['Democracy', 'Economy', 'Freedom', 'Liberty']
    
    # Generate plots using method chaining pattern
    plots_created = []
    
    try:
        # Sentiment trends
        analyzer.plot_sentiment_trends(topics, output_dir / 'sentiment_trends.png')
        plots_created.append('sentiment_trends.png')
        
        # Economic indicators
        analyzer.plot_economic_indicators(output_dir / 'economic_indicators.png')
        plots_created.append('economic_indicators.png')
        
        # CCM results (only if we have results)
        if any(ccm_results.values()):
            analyzer.plot_ccm_results(ccm_results, output_dir / 'ccm_results.png')
            plots_created.append('ccm_results.png')
        
        logger.info(
            "Created %d publication-quality figures",
            len(plots_created),
        )
        
    except Exception:
        logger.exception("Visualization error while generating figures")
        logger.info(
            "This may occur with sample data - figures will be generated with real data"
        )


def demonstrate_reporting(analyzer, ccm_results):
    """Show comprehensive reporting capabilities."""
    logger.info("Analysis report")
    
    try:
        # Generate comprehensive report
        report = analyzer.generate_summary_report(ccm_results)
        
        # Show key sections of report
        report_lines = report.split('\n')
        for line in report_lines[:15]:  # Show first 15 lines
            logger.info(line)
        
        if len(report_lines) > 15:
            logger.info("... (truncated for demo)")
        
    except Exception:
        logger.exception("Report generation error while generating analysis report")


def demonstrate_key_findings():
    """Highlight the main research insights."""
    logger.info("Key research insights")
    
    logger.info("Term frequency has strong causal relationships with sentiment.")
    logger.info(
        "Economic indicators have relatively weak direct relationships with sentiment."
    )
    logger.info(
        "Discourse intensity appears to drive sentiment more than economic indicators."
    )
    logger.info("CCM is applied here to historical sentiment analysis.")
    logger.info(
        "Nonlinear dynamics reveal additional causal patterns beyond linear methods."
    )


def main():
    """Main demonstration function."""
    try:
        # Run demonstrations
        analyzer, ccm_results = demonstrate_basic_analysis()
        demonstrate_visualizations(analyzer, ccm_results)
        demonstrate_reporting(analyzer, ccm_results)
        demonstrate_key_findings()
        
        logger.info("Demo complete. Check demo_figures/ for outputs.")
        logger.info("Next steps:")
        logger.info("Explore the Jupyter tutorial: notebooks/ccm_tutorial.ipynb")
        logger.info("Run analysis on your own historical text data.")
        logger.info("Experiment with different CCM parameters.")
        logger.info("Apply CCM to other digital humanities research questions.")
        
    except Exception:
        logger.exception("Error during demo")
        logger.info(
            "Tip: Make sure you're running from the repository root directory."
        )


if __name__ == "__main__":
    # Configure logging only when run as a script, so imports don't override
    # application-level logging configuration.
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
    )
    main()

