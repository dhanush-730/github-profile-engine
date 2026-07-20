from pathlib import Path
import yaml


class Config:
    def __init__(self):
        config_path = Path(__file__).parent.parent / "config" / "profile.yaml"

        with open(config_path, "r", encoding="utf-8") as file:
            self.data = yaml.safe_load(file)

    def get(self, key, default=None):
        return self.data.get(key, default)


if __name__ == "__main__":
    config = Config()

    print(config.get("name"))
    print(config.get("github"))