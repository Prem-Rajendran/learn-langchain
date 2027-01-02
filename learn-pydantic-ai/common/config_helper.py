import os

OPENAI_API_KEY_NAME = "OPENAI_API_KEY"
OPENAI_MODEL_NAME = "OPENAI_MODEL"


class ConfigError(Exception):
    """Base exception for all configuration-related errors."""

    pass


class ConfigMissingError(ConfigError):
    """Raised when a required configuration key or environment variable is missing."""

    def __init__(self, key: str, source: str = "environment"):
        self.key = key
        self.source = source
        message = f"Missing required configuration '{key}' in {source}."
        super().__init__(message)


def get_config_key(key_name: str, required: bool = True) -> str:
    val = os.getenv(key_name)
    if not val and required:
        raise ConfigMissingError(key_name)

    if not val:
        print(f"WARNING: {key_name} is not set")
        return ""

    print(f"Resolved config for '{key_name}'...")
    return val


def check_config_key(key_name: str) -> None:
    val = os.getenv(key_name)
    if not val:
        raise ConfigMissingError(key_name)

    print(f"Resolved config for '{key_name}'...")
