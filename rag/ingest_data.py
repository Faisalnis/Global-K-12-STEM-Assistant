# rag/ingest_data.py

import os
import sys

# Ensure the parent directory is in sys.path to allow clean imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from rag.vector_store import VectorStore

# Initial curated dataset of STEM learning standards
STEM_DATASET = [
    {
        "id": "std_sci_1",
        "document": "NGSS MS-PS2-2: Plan an investigation to provide evidence that the change in an object's motion depends on the sum of the forces on the object and the mass of the object.",
        "metadata": {"subject": "Science", "grade_level": "Middle School (Grades 6-8)", "code": "MS-PS2-2", "topic": "Physics & Forces"}
    },
    {
        "id": "std_sci_2",
        "document": "NGSS MS-LS2-1: Analyze and interpret data to provide evidence for the effects of resource availability on organisms and populations of organisms in an ecosystem.",
        "metadata": {"subject": "Science", "grade_level": "Middle School (Grades 6-8)", "code": "MS-LS2-1", "topic": "Biology & Ecosystems"}
    },
    {
        "id": "std_sci_3",
        "document": "NGSS HS-PS1-1: Use the periodic table as a model to predict the relative properties of elements based on the patterns of electrons in the outermost energy levels of atoms.",
        "metadata": {"subject": "Science", "grade_level": "High School (Grades 9-12)", "code": "HS-PS1-1", "topic": "Chemistry & Matter"}
    },
    {
        "id": "std_tech_1",
        "document": "CSTA 2-AP-10: Use flowcharts and/or pseudocode to address complex problems as algorithms, utilizing control structures (conditionals, loops).",
        "metadata": {"subject": "Technology", "grade_level": "Middle School (Grades 6-8)", "code": "2-AP-10", "topic": "Intro to Programming (Python/Scratch)"}
    },
    {
        "id": "std_tech_2",
        "document": "CSTA 3A-AP-13: Illustrate how biological systems or physical processes can be modeled through computer simulation programs.",
        "metadata": {"subject": "Technology", "grade_level": "High School (Grades 9-12)", "code": "3A-AP-13", "topic": "Artificial Intelligence & Machine Learning"}
    },
    {
        "id": "std_eng_1",
        "document": "NGSS MS-ETS1-2: Evaluate competing design solutions using a systematic process to determine how well they meet the criteria and constraints of the problem.",
        "metadata": {"subject": "Engineering", "grade_level": "Middle School (Grades 6-8)", "code": "MS-ETS1-2", "topic": "Robotics & Arduino/Micro:bit"}
    },
    {
        "id": "std_eng_2",
        "document": "NGSS HS-ETS1-3: Evaluate a solution to a complex real-world problem based on prioritized criteria and trade-offs that account for a range of constraints, including cost, safety, reliability, and aesthetics.",
        "metadata": {"subject": "Engineering", "grade_level": "High School (Grades 9-12)", "code": "HS-ETS1-3", "topic": "Renewable Energy Systems"}
    },
    {
        "id": "std_math_1",
        "document": "CCSS.MATH.CONTENT.8.SP.A.1: Construct and interpret scatter plots for bivariate measurement data to investigate patterns of association between two quantities.",
        "metadata": {"subject": "Mathematics", "grade_level": "Middle School (Grades 6-8)", "code": "8.SP.A.1", "topic": "Probability & Data Analysis"}
    },
    {
        "id": "std_math_2",
        "document": "CCSS.MATH.CONTENT.HSG.CO.A.1: Know precise definitions of angle, circle, perpendicular line, parallel line, and line segment, based on the undefined notions of point, line, distance along a line, and distance around a circular arc.",
        "metadata": {"subject": "Mathematics", "grade_level": "High School (Grades 9-12)", "code": "HSG.CO.A.1", "topic": "Geometry & Spatial Reasoning"}
    }
]

def ingest_all():
    print("=" * 60)
    print("Starting STEM Dataset Ingestion into ChromaDB...")
    print("=" * 60)
    
    vs = VectorStore()
    
    # Wipe old collection to ensure a clean state
    print("Cleaning vector store collection...")
    vs.clear_collection()
    
    # Process inputs
    docs = [item["document"] for item in STEM_DATASET]
    metadatas = [item["metadata"] for item in STEM_DATASET]
    ids = [item["id"] for item in STEM_DATASET]
    
    # Insert
    print(f"Writing {len(docs)} documents into collection '{vs.collection_name}'...")
    vs.add_documents(documents=docs, metadatas=metadatas, ids=ids)
    
    print(f"Success! Ingested completed. Total documents stored: {vs.count()}")
    print("=" * 60)

if __name__ == "__main__":
    ingest_all()
