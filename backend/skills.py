import re
SKILLS = [
 "python","javascript","typescript","java","c++","html","css","react","node.js","express",
 "fastapi","flask","django","mongodb","mysql","postgresql","sqlite","git","github","docker",
 "machine learning","deep learning","nlp","computer vision","data analytics","pandas","numpy",
 "scikit-learn","tensorflow","pytorch","tailwind css","vite","rest api","api","sql","firebase",
 "aws","azure","linux","data structures","algorithms","oop","jwt","authentication"
]
ALIASES = {"js":"javascript","ts":"typescript","node":"node.js","ml":"machine learning","ai":"machine learning","postgres":"postgresql","tailwind":"tailwind css","apis":"api"}
def normalize(text):
    t = " " + text.lower().replace("-", " ") + " "
    for a,b in ALIASES.items():
        t = t.replace(f" {a} ", f" {b} ")
    return t
def extract(text):
    t = normalize(text)
    return sorted({s for s in SKILLS if re.search(r"(?<![a-z0-9+#.])" + re.escape(s) + r"(?![a-z0-9+#])", t)})
def analyze(resume, jd):
    r, j = set(extract(resume)), set(extract(jd))
    matched = sorted(r & j); missing = sorted(j - r); extra = sorted(r - j)
    score = round(100 * len(matched) / len(j)) if j else 0
    suggestions = []
    if missing: suggestions.append(f"Add proof of these missing skills if you have them: {', '.join(missing[:6])}.")
    if score < 50: suggestions.append("Tailor your skills section and project bullets to this job description.")
    if "github" not in r: suggestions.append("Add your GitHub profile link.")
    if not any(x in resume.lower() for x in ["project","intern"]): suggestions.append("Add a Projects or Internship section with measurable results.")
    if score >= 75: suggestions.append("Strong match — highlight matched skills near the top of your resume.")
    return {"match_score":score,"matched_skills":matched,"missing_skills":missing,"extra_skills":extra,"suggestions":suggestions}
