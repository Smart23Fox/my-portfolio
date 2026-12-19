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
        """Validate field types and values, then defensively freeze technologies."""
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Project name must be a non-empty string.")
        if not isinstance(self.description, str) or not self.description.strip():
            raise ValueError("Project description must be a non-empty string.")

        if isinstance(self.technologies, (str, bytes)):
            raise ValueError("Technologies must be a sequence of non-empty strings.")
        try:
            technologies = tuple(self.technologies)
        except TypeError as exc:
            raise ValueError(
                "Technologies must be a sequence of non-empty strings."
            ) from exc

        if not technologies or any(
            not isinstance(technology, str) or not technology.strip()
            for technology in technologies
        ):
            raise ValueError("Provide at least one non-empty technology.")
        object.__setattr__(self, "technologies", technologies)

        if self.repository_url is not None:
            if (
                not isinstance(self.repository_url, str)
                or any(character.isspace() for character in self.repository_url)
            ):
                raise ValueError("Repository URL must be an absolute HTTP(S) URL.")
            try:
                parsed_url = urlsplit(self.repository_url)
                hostname = parsed_url.hostname
                parsed_url.port  # Access validates that the port is numeric and in range.
            except ValueError as exc:
                raise ValueError(
                    "Repository URL must be an absolute HTTP(S) URL."
                ) from exc
            if (
                parsed_url.scheme not in {"http", "https"}
                or not hostname
                or parsed_url.username is not None
                or parsed_url.password is not None
            ):
                raise ValueError("Repository URL must be an absolute HTTP(S) URL.")
