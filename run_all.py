import sys
import os

def run_pipeline():
    print("====================================================")
    print("      WEBSITE REDESIGN STATISTICAL PIPELINE         ")
    print("====================================================\n")
    
    # 1. Generate visitor session data
    print("[Step 1/3] Generating simulated visitor sessions...")
    import generate_data
    generate_data.generate_ab_test_data()
    print("Done.\n")
    
    # 2. Run statistical hypothesis testing
    print("[Step 2/3] Performing statistical hypothesis tests...")
    import analyze_hypothesis
    analyze_hypothesis.run_statistical_analysis()
    print("Done.\n")
    
    # 3. Generate presentation deck
    print("[Step 3/3] Constructing PowerPoint slide deck...")
    import generate_presentation
    generate_presentation.create_deck()
    print("Done.\n")
    
    print("====================================================")
    print("   Pipeline execution complete! Created files:      ")
    print("   1. website_ab_test_data.csv                      ")
    print("   2. ab_test_key_metrics.png                       ")
    print("   3. session_duration_distribution.png             ")
    print("   4. hypothesis_testing_summary.md                 ")
    print("   5. website_impact_presentation.pptx              ")
    print("====================================================")

if __name__ == "__main__":
    run_pipeline()
