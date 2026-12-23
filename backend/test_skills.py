from skills import analyze
def test_match():
    r = analyze("Python React GitHub project", "Need Python, React, Node.js and Docker")
    assert r["match_score"] == 50
    assert "node.js" in r["missing_skills"]
