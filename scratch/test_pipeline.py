# scratch/test_pipeline.py

import os
import sys
import json

# Ensure project root is in path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.orchestrator_agent import OrchestratorAgent

def test_pipeline():
    print("=" * 60)
    print("Running multi-agent integration test...")
    print("=" * 60)
    
    # Configure input payload
    payload = {
        "grade": "Middle School (Grades 6-8)",
        "subject": "Science",
        "topic": "Gravity",
        "language": "English",
        "additional_notes": "Focus on hands-on building of a drop tower using paper cups."
    }
    
    print(f"Input: {json.dumps(payload, indent=2)}")
    
    # Run orchestrator
    orchestrator = OrchestratorAgent()
    response = orchestrator.run(payload)
    
    print("\n" + "=" * 60)
    print("Execution Result Status:", response.get("status"))
    print("Execution Duration:", response.get("metadata", {}).get("execution_time_seconds"), "seconds")
    print("=" * 60)
    
    results = response.get("results", {})
    for key, val in results.items():
        print(f"\n[{key.upper()}] keys generated: {list(val.keys())}")
        if key == "curriculum":
            print(f"  Vocabulary: {val.get('key_vocabulary')}")
            print(f"  Standards aligned count: {len(val.get('standards_alignment', []))}")
        elif key == "parent_report":
            print(f"  Letter Intro: {val.get('family_letter_intro')}")
            print(f"  Home Activity: {val.get('recommended_home_activity')}")

    print("\nIntegration test complete!")

if __name__ == "__main__":
    test_pipeline()
