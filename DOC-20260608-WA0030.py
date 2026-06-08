import json
import os
import datetime

# Database file for Skill Vintage
DB_FILE = "skill_vintage_db.json"

# AI/ML & Entrepreneurial Weakness Engine
GROWTH_MAP = {
    "AI/ML Models": "1 week: Deploy 1 Scikit-Learn model + optimize hyper-parameters daily.",
    "Data Pipelines": "1 week: Build 1 ETL pipeline using Pandas/SQL daily.",
    "System Architecture": "1 week: Diagram 1 scalable microservice architecture daily.",
    "Startup Scaling": "1 week: Pitch your MVP to 5 potential users daily.",
    "Database Optimization": "1 week: Refactor 1 slow database query daily.",
    "API Development": "1 week: Write 1 RESTful endpoint with FastApi daily.",
    "Cloud Deployment": "1 week: Deploy 1 containerized app to AWS/GCP.",
    "Frontend UX": "1 week: Improve 1 interface flow using React/Tailwind.",
    "Product Management": "1 week: Update product roadmap + user story backlog.",
    "Cybersecurity": "1 week: Run 1 penetration test on local endpoints.",
    "Market Analysis": "1 week: Analyze 3 competitor SaaS products daily.",
    "Sales Funnel": "1 week: Optimize 1 landing page conversion rate.",
    "Network Security": "1 week: Audit firewall rules + log suspicious packets.",
    "Leadership": "1 week: Conduct 1 peer review + feedback session.",
    "Ethics in AI": "1 week: Audit 1 model for bias + write mitigation report."
}

def load_data():
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, "r") as f: return json.load(f)
        except: return {"entrepreneurs": []}
    return {"entrepreneurs": []}

def main():
    print("--- Skill Vintage: Entrepreneurial AI/ML Growth Tracker ---")
    
    # Strict Input Order
    name = input("Developer/Entrepreneur Name: ")
    org = input("Organization/Company: ")
    course = input("Project/Role: ")
    strength = input("Core Technical Strength: ")
    
    print(f"\nAvailable Skill Weaknesses: {', '.join(GROWTH_MAP.keys())}")
    weakness = input("Enter current area of weakness: ").strip().title()
    
    # Roadmap Generation
    roadmap = GROWTH_MAP.get(weakness, "Execute 1 R&D sprint daily.")
    print(f"\n--- 7-Day Growth Roadmap for {weakness} ---\n{roadmap}")

    # Nutrition/Well-being Integration
    if input("\nNeed Nutritional Performance Plan? (Yes/No): ").strip().lower() == 'yes':
        diet = input("Dietary Preference (Veg/Non-Veg): ")
        print("Performance Foods: High Protein, Omega-3s, Complex Carbs, Hydration.")
    
    # Save History
    data = load_data()
    data["entrepreneurs"].append({
        "name": name, "org": org, "project": course, 
        "strength": strength, "weakness": weakness, "roadmap": roadmap
    })
    
    with open(DB_FILE, "w") as f: json.dump(data, f, indent=4)
    print("\n✅ Skill Vintage Database Updated.")

    if input("Fetch History Log? (Yes/No): ").strip().lower() == 'yes':
        print(json.dumps(data["entrepreneurs"], indent=2))

if __name__ == "__main__":
    main()