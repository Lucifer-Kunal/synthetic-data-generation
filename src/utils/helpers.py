def validate_table_definition(table):
    required_keys = {"name", "num_rows", "fields"}
    if not required_keys.issubset(table.keys()):
        raise ValueError(f"Table definition is missing required keys: {required_keys - table.keys()}")

def format_field_name(field_name):
    return field_name.strip().lower().replace(" ", "_")

def validate_config(config):
    if "tables" not in config:
        raise ValueError("Configuration must contain 'tables' key.")
    for table in config["tables"]:
        validate_table_definition(table)