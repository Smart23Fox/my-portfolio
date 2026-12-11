"""Example entry point for the portfolio starter."""


def get_profile() -> dict[str, str | list[str]]:
    """Return editable example profile data for the portfolio."""
    return {
        "role": "Python Developer",
        "summary": "I build reliable, maintainable Python applications and automation.",
        "skills": ["Python", "REST APIs", "SQL", "pytest", "Git"],
    }


def main() -> None:
    """Print a concise profile summary."""
    profile = get_profile()
    print(f'{profile["role"]}: {profile["summary"]}')
    print("Skills: " + ", ".join(profile["skills"]))


if __name__ == "__main__":
    main()
