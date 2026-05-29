import json
import yaml
import tomllib


class ConfigParser:

    @staticmethod
    def parse_yaml(path: str):
        with open(path, "r", encoding="utf-8") as file:
            return yaml.safe_load(file)

    @staticmethod
    def parse_json(path: str):
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    @staticmethod
    def parse_toml(path: str):
        with open(path, "rb") as file:
            return tomllib.load(file)
