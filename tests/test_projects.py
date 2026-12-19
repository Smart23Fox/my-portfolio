import pytest

from portfolio.projects import Project


def test_project_accepts_valid_details():
    project = Project(
        name="Task Tracker API",
        description="A REST API for managing tasks.",
        technologies=("Python", "FastAPI", "pytest"),
        repository_url="https://github.com/example/task-tracker",
    )

    assert project.name == "Task Tracker API"
    assert project.technologies == ("Python", "FastAPI", "pytest")


def test_project_normalizes_mutable_technologies_input():
    technologies = ["Python", "FastAPI"]
    project = Project(
        name="Example",
        description="An example project.",
        technologies=technologies,
    )

    technologies.append("pytest")

    assert project.technologies == ("Python", "FastAPI")
    assert isinstance(project.technologies, tuple)


@pytest.mark.parametrize(
    ("field_values", "message"),
    [
        ({"name": " "}, "Project name"),
        ({"name": None}, "Project name"),
        ({"name": 42}, "Project name"),
        ({"description": ""}, "Project description"),
        ({"description": None}, "Project description"),
        ({"description": 42}, "Project description"),
        ({"technologies": ()}, "at least one"),
        ({"technologies": ("Python", " ")}, "at least one"),
        ({"technologies": ("Python", 42)}, "at least one"),
        ({"technologies": "Python"}, "sequence"),
    ],
)
def test_project_rejects_incomplete_details(field_values, message):
    values = {
        "name": "Example",
        "description": "An example project.",
        "technologies": ("Python",),
    }
    values.update(field_values)

    with pytest.raises(ValueError, match=message):
        Project(**values)


@pytest.mark.parametrize(
    "url",
    [
        "github.com/example/repo",
        "ftp://example.com/repo",
        123,
        "https:///repo",
        "https://example.com:invalid/repo",
        "https://example.com:99999/repo",
        "https://bad host/repo",
        "https://user@example.com/repo",
        "https://user:secret@example.com/repo",
        "https://example.com/repo name",
        "https://example.com/repo\\n",
        "https://[not-ip]/repo",
        "https://[::gg]/repo",
    ],
)
def test_project_rejects_invalid_repository_url(url):
    with pytest.raises(ValueError, match="absolute HTTP"):
        Project(
            name="Example",
            description="An example project.",
            technologies=("Python",),
            repository_url=url,
        )


def test_project_is_immutable():
    project = Project("Example", "An example project.", ("Python",))

    with pytest.raises(AttributeError):
        project.name = "Changed"
