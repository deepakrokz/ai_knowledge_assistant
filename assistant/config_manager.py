import json
from pathlib import Path


DEFAULT_CONFIG_PATH = Path(__file__).resolve().parent.parent / "config" / "settings.json"


def load_configuration(config_path=DEFAULT_CONFIG_PATH):
    """Load and validate application settings from JSON."""
    path = Path(config_path)
    with path.open("r", encoding="utf-8") as file:
        config = json.load(file)

    required = {
        "app_name", "model_name", "temperature", "max_tokens",
        "user_name", "memory_enabled", "knowledge_folder", "history_file"
    }
    missing = required.difference(config)
    if missing:
        raise ValueError(f"Missing configuration keys: {', '.join(sorted(missing))}")

    if not isinstance(config["temperature"], (int, float)):
        raise ValueError("temperature must be a number")
    if not isinstance(config["max_tokens"], int) or config["max_tokens"] <= 0:
        raise ValueError("max_tokens must be a positive integer")
    if not isinstance(config["memory_enabled"], bool):
        raise ValueError("memory_enabled must be true or false")

    # Resolve relative paths from the project root, not the caller's working directory.
    project_root = Path(__file__).resolve().parent.parent
    for key in ("knowledge_folder", "history_file"):
        value = Path(config[key])
        config[key] = str(value if value.is_absolute() else project_root / value)

    return config


def display_configuration(config):
    """Display non-secret application settings."""
    print("\nActive application configuration")
    for key, value in config.items():
        print(f"{key}: {value}")
