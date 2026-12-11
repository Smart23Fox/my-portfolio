"""Validated data model for portfolio projects."""

from dataclasses import dataclass
from urllib.parse import urlsplit


@dataclass(frozen=True, slots=True)
class Project:
    """A project displayed in the developer portfolio."""

    name: str
    description: str
    technologies: tuple[str, ...]
    repository_url: str | None = None

    def __post_init__(self) -> None:
        """Reject incomplete project details and malformed repository URLs."""
        if not self.name.strip():
            raise ValueError("Project name must not be empty.")
        if not self.description.strip():
            raise ValueError("Project description must not be empty.")
        if not self.technologies or any(
            not technology.strip() for technology in self.technologies
        ):
            raise ValueError("Provide at least one non-empty technology.")

        if self.repository_url is not None:
            parsed_url = urlsplit(self.repository_url)
            if parsed_url.scheme not in {"http", "https"} or not parsed_url.netloc:
                raise ValueError("Repository URL must be an absolute HTTP(S) URL.")
