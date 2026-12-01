import csv
import json
from pathlib import Path
from robot.api.deco import keyword, library
from factories.users import create_user

@library(auto_keywords=False)
class TestData:
    @keyword
    def load_json(self, path):
        return json.loads(Path(path).read_text(encoding="utf8"))

    @keyword
    def load_csv(self, path):
        with Path(path).open(encoding="utf8", newline="") as stream:
            return list(csv.DictReader(stream))

    @keyword
    def generate_user(self):
        return create_user()
