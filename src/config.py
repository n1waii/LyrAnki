import yaml

def load_config(path: str) -> dict:
    """Loads configuration from a YAML file."""
    with open(path, 'r', encoding='utf-8') as file:
        return yaml.safe_load(file)
