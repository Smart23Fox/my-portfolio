from portfolio.main import get_profile, main


def test_profile_contains_role_summary_and_skills():
    profile = get_profile()

    assert profile["role"] == "Python Developer"
    assert profile["summary"]
    assert "Python" in profile["skills"]


def test_main_prints_profile_summary(capsys):
    main()

    output = capsys.readouterr().out
    assert "Python Developer:" in output
    assert "Skills: Python, REST APIs, SQL, pytest, Git" in output
