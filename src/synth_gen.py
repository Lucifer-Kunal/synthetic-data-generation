import json
import os
import random
import numpy as np
import pandas as pd
from generators.factory import GeneratorFactory

class SyntheticDataGenerator:
    def __init__(self, config_path):
        with open(config_path, "r") as f:
            self.config = json.load(f)
        random.seed(self.config.get("seed", 42))
        np.random.seed(self.config.get("seed", 42))
        self.output_format = self.config.get("output", {}).get("format", "csv")
        self.output_path = self.config.get("output", {}).get("path", "./output")
        os.makedirs(self.output_path, exist_ok=True)

    def generate(self):
        tables_data = {}

        for table in self.config["tables"]:
            name = table["name"]
            num_rows = table["num_rows"]
            fields = table["fields"]

            generators = {f["name"]: GeneratorFactory.create(f, tables_data) for f in fields}

            data = {fname: [] for fname in generators}

            for _ in range(num_rows):
                for fname, gen in generators.items():
                    # generator may be a callable or object implementing __call__
                    value = gen()
                    data[fname].append(value)

            df = pd.DataFrame(data)
            # store column lists for fk lookups
            tables_data[name] = data

            out_file = os.path.join(self.output_path, f"{name}.{self.output_format}")
            if self.output_format == "csv":
                df.to_csv(out_file, index=False)
            elif self.output_format == "json":
                df.to_json(out_file, orient="records", lines=True)
            print(f"Generated {num_rows} rows for table '{name}' → {out_file}")

if __name__ == "__main__":
    gen = SyntheticDataGenerator("config.json")
    gen.generate()