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


@pytest.mark.parametrize(
    ("field_values", "message"),
    [
        ({"name": " "}, "Project name"),
        ({"description": ""}, "Project description"),
        ({"technologies": ()}, "at least one"),
        ({"technologies": ("Python", " ")}, "at least one"),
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


@pytest.mark.parametrize("url", ["github.com/example/repo", "ftp://example.com/repo"])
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
