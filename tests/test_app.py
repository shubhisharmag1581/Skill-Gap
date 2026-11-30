from app import analyze
def test_gap():
 x=analyze("Python React SQL", "Python React Docker AWS")
 assert "docker" in x["missing"] and x["score"] >= 0
