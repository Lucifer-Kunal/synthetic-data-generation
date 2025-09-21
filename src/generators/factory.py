import random
from .builtin import (
    IntegerGenerator,
    StringGenerator,
    DateGenerator,
    ChoiceGenerator,
    SequenceGenerator,
    GaussianGenerator,
)


class GeneratorFactory:
    @staticmethod
    def create(field_definition, tables_data):
        generator_type = field_definition.get("type")

        if generator_type == "integer":
            constraints = field_definition.get("constraints", {})
            min_v = constraints.get("min", constraints.get("min_value", field_definition.get("min", 0)))
            max_v = constraints.get("max", constraints.get("max_value", field_definition.get("max", 100)))
            return IntegerGenerator(min_v, max_v)

        if generator_type == "string":
            constraints = field_definition.get("constraints", {})
            length_cfg = constraints.get("length") or {}
            min_l = length_cfg.get("min")
            max_l = length_cfg.get("max")
            fmt = constraints.get("format")
            # if explicit length provided at top-level use it as default
            length = field_definition.get("length", 10)
            return StringGenerator(length, min_length=min_l, max_length=max_l, fmt=fmt)

        if generator_type == "date":
            constraints = field_definition.get("constraints", {})
            start = constraints.get("start_date") or field_definition.get("start_date", "2020-01-01")
            end = constraints.get("end_date") or field_definition.get("end_date", "2020-12-31")
            return DateGenerator(start, end)

        if generator_type == "choice":
            return ChoiceGenerator(field_definition.get("choices", []))

        if generator_type == "sequence":
            return SequenceGenerator(field_definition.get("start", 0))

        if generator_type == "gaussian":
            return GaussianGenerator(field_definition.get("mean", 0), field_definition.get("std", 1))

        if generator_type == "float":
            constraints = field_definition.get("constraints", {})
            min_v = constraints.get("min", field_definition.get("min", 0.0))
            max_v = constraints.get("max", field_definition.get("max", 1.0))
            from .builtin import FloatGenerator

            return FloatGenerator(min_v, max_v)

        if generator_type == "fk":
            # foreign-key reference to another table's column
            ref = field_definition.get("ref")  # expected format 'table.column'
            if not ref:
                raise ValueError("fk type requires 'ref' property")

            table_name, col_name = ref.split(".")

            def fk_generator():
                table = tables_data.get(table_name, {})
                col = table.get(col_name, [])
                if not col:
                    return None
                return random.choice(col)

            return fk_generator

        raise ValueError(f"Unknown generator type: {generator_type}")