import json
import os

def load_config(config_path):
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Configuration file not found: {config_path}")

    with open(config_path, "r") as f:
        config = json.load(f)

    validate_config(config)
    return config

def validate_config(config):
    required_fields = ["tables", "output"]
    
    for field in required_fields:
        if field not in config:
            raise ValueError(f"Missing required field in configuration: {field}")

    for table in config.get("tables", []):
        if "name" not in table or "num_rows" not in table or "fields" not in table:
            raise ValueError("Each table must have 'name', 'num_rows', and 'fields' defined.")

        for field in table["fields"]:
            if "name" not in field or "type" not in field:
                raise ValueError("Each field must have 'name' and 'type' defined.")