import random
import string
import pandas as pd
import numpy as np
from datetime import datetime, timedelta


class IntegerGenerator:
    def __init__(self, min_value=0, max_value=100):
        self.min_value = min_value
        self.max_value = max_value

    def __call__(self):
        return random.randint(self.min_value, self.max_value)


class StringGenerator:
    def __init__(self, length=10, min_length=None, max_length=None, fmt=None):
        self.length = length
        self.min_length = min_length
        self.max_length = max_length
        self.fmt = fmt

    def __call__(self):
        if self.fmt == "email":
            # simple email generation: name@domain.tld
            user = ''.join(random.choice(string.ascii_lowercase) for _ in range(8))
            domain = ''.join(random.choice(string.ascii_lowercase) for _ in range(5))
            return f"{user}@{domain}.com"

        if self.min_length is not None or self.max_length is not None:
            min_l = self.min_length or self.length
            max_l = self.max_length or self.length
            length = random.randint(min_l, max_l)
        else:
            length = self.length

        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for _ in range(length))


class DateGenerator:
    def __init__(self, start_date='2020-01-01', end_date='2020-12-31'):
        self.start_date = pd.to_datetime(start_date)
        self.end_date = pd.to_datetime(end_date)
        self.range = (self.end_date - self.start_date).days

    def __call__(self):
        days = random.randint(0, max(self.range, 0))
        return (self.start_date + pd.Timedelta(days=days)).date().isoformat()


class ChoiceGenerator:
    def __init__(self, choices):
        self.choices = list(choices)

    def __call__(self):
        return random.choice(self.choices)


class SequenceGenerator:
    def __init__(self, start=0):
        self.current = start

    def __call__(self):
        val = self.current
        self.current += 1
        return val


class GaussianGenerator:
    def __init__(self, mean=0, std=1):
        self.mean = mean
        self.std = std

    def __call__(self):
        return float(np.random.normal(self.mean, self.std))


class FloatGenerator:
    def __init__(self, min_value=0.0, max_value=1.0):
        self.min_value = float(min_value)
        self.max_value = float(max_value)

    def __call__(self):
        return random.uniform(self.min_value, self.max_value)
