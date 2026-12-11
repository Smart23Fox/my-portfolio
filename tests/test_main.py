from portfolio.main import get_profile


def test_profile_contains_role_summary_and_skills():
    profile = get_profile()

    assert profile["role"] == "Python Developer"
    assert profile["summary"]
    assert "Python" in profile["skills"]
