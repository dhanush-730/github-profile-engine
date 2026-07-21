from pathlib import Path
import yaml

class Config:

    def __init__(self):
        root = Path(__file__).resolve().parent.parent
        self.config_path = root / "config" / "profile.yaml"

        with open(self.config_path, "r", encoding="utf-8") as file:
            self.data = yaml.safe_load(file)

    def get(self, key, default=None):
        return self.data.get(key, default)