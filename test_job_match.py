from core import extract_skills, compare_resume_to_job

def test_extracts_known_skills_without_partial_word_matches():
    assert extract_skills("Python, AutoCAD and BIM") == ["autocad", "bim", "python"]
    assert "sql" not in extract_skills("NoSQL developer")

def test_comparison_reports_matches_and_gaps():
    result = compare_resume_to_job("Python and AutoCAD", "Python, AutoCAD, Revit")
    assert result["matched"] == ["autocad", "python"]
    assert result["missing"] == ["revit"]
    assert result["score"] == 66.7

def test_empty_job_description_has_zero_score():
    assert compare_resume_to_job("Python", "unlisted specialty")["score"] == 0.0
