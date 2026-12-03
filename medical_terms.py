"""Small, editable phrase lists for an educational medical-text demo.

This is dictionary matching only. It does not diagnose conditions or infer
whether a medicine or condition applies to a particular person.
"""

import re

MEDICAL_TERMS = {
    "Symptoms": [
        "abdominal pain",
        "shortness of breath",
        "chest pain",
        "sore throat",
        "back pain",
        "joint pain",
        "headache",
        "fever",
        "cough",
        "nausea",
        "vomiting",
        "fatigue",
        "dizziness",
        "rash",
        "runny nose",
        "muscle pain",
    ],
    "Conditions": [
        "high blood pressure",
        "type 2 diabetes",
        "diabetes",
        "hypertension",
        "asthma",
        "migraine",
        "pneumonia",
        "anemia",
        "influenza",
        "bronchitis",
        "arthritis",
        "infection",
        "allergy",
    ],
    "Medicines": [
        "acetaminophen",
        "paracetamol",
        "ibuprofen",
        "aspirin",
        "metformin",
        "insulin",
        "amoxicillin",
        "cetirizine",
        "salbutamol",
        "omeprazole",
    ],
    "Tests and procedures": [
        "complete blood count",
        "blood test",
        "urine test",
        "chest x-ray",
        "x-ray",
        "ct scan",
        "mri",
        "ultrasound",
        "ecg",
        "electrocardiogram",
        "biopsy",
    ],
    "Body parts": [
        "stomach",
        "abdomen",
        "throat",
        "lungs",
        "heart",
        "skin",
        "head",
        "chest",
        "knee",
        "back",
        "arm",
        "leg",
    ],
}

# Make a reverse lookup and prefer longer terms (e.g. "chest pain" before
# "chest") so the longer medical phrase is returned as one match.
TERM_TO_CATEGORY = {
    term.lower(): category
    for category, terms in MEDICAL_TERMS.items()
    for term in terms
}
_SORTED_TERMS = sorted(TERM_TO_CATEGORY, key=len, reverse=True)
_PATTERN = re.compile(
    r"(?<!\w)(?:" + "|".join(re.escape(term) for term in _SORTED_TERMS) + r")(?!\w)",
    flags=re.IGNORECASE,
)


def extract_medical_terms(text: str) -> list[dict]:
    """Find exact dictionary terms in text and return their positions."""
    matches = []
    for match in _PATTERN.finditer(text):
        matched_text = match.group(0)
        category = TERM_TO_CATEGORY[matched_text.lower()]
        matches.append(
            {
                "category": category,
                "term": matched_text,
                "start": match.start(),
                "end": match.end(),
            }
        )
    return matches
