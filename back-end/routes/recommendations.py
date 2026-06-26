from fastapi import APIRouter, HTTPException, Query
from typing import Optional
import json
from pathlib import Path
import joblib
import importlib.util
import sys

router = APIRouter()

# Base directory of your backend
BASE_DIR = Path(__file__).resolve().parent.parent

# File paths
UNIVERSITY_FILE = BASE_DIR / "data" / "universities.json"
SCHOLARSHIP_FILE = BASE_DIR / "data" / "scholarships.json"
RESULT_FILE = BASE_DIR / "data" / "result.json"
MODEL_FILE = BASE_DIR / "ml" / "model.pkl"
NLP_FILE = BASE_DIR / "ml" / "nlp.py"

# ================= Load NLP module dynamically =================
spec = importlib.util.spec_from_file_location("nlp", NLP_FILE)
nlp = importlib.util.module_from_spec(spec)
sys.modules["nlp"] = nlp
spec.loader.exec_module(nlp)
# ================================================================

# Load JSON data
with open(UNIVERSITY_FILE, "r") as f:
    universities = json.load(f)

with open(SCHOLARSHIP_FILE, "r") as f:
    scholarships = json.load(f)

# Load ML model
model = joblib.load(MODEL_FILE) if MODEL_FILE.exists() else None


@router.get("/")
def get_recommendation(
    language: str = Query("en"),
    city: Optional[str] = Query(None)
):
    if not RESULT_FILE.exists():
        raise HTTPException(status_code=400, detail="Quiz not completed")

    with open(RESULT_FILE, "r") as f:
        result = json.load(f)

    career_tag = result.get("career_tag")
    confidence = result.get("confidence", 0.5)
    career_scholarships = scholarships.get(career_tag, [])

    career_data = universities.get(career_tag)
    if not career_data:
        raise HTTPException(status_code=404, detail="Invalid career tag")

    # ================= NLP Integration =================
    nlp_insight = nlp.get_career_insight(career_tag, language)
    nlp_text = nlp_insight["text"]
    # ====================================================

    # Language-specific explanation
    if language == "ur":
        explanation = (
            f"آپ کی تعلیمی کارکردگی اور صلاحیت کی بنیاد پر، "
            f"{career_data['career']} آپ کے لیے ایک موزوں شعبہ ہے۔"
        )
    else:
        explanation = (
            f"Based on your academic background and aptitude, "
            f"{career_data['career']} is a strong match for you."
        )

    full_explanation = f"{explanation}\n\n{nlp_text}"

    # ================= City Filtering =================
    all_universities = career_data["universities"]

    if city and city.lower() != "all":
        filtered = [
            u["name"] for u in all_universities
            if u.get("city", "").lower() == city.lower()
        ]
    else:
        filtered = [u["name"] for u in all_universities]
    # ==================================================

    return {
        "career": career_data["career"],
        "confidence": confidence,
        "degree_programs": career_data["degrees"],
        "universities": filtered,
        "scholarships": career_scholarships,
        "explanation": full_explanation
    }


@router.get("/cities")
def get_cities():
    """Return all unique cities across all career tracks."""
    city_set = set()
    for career_data in universities.values():
        for u in career_data.get("universities", []):
            if "city" in u:
                city_set.add(u["city"])
    return sorted(city_set)
