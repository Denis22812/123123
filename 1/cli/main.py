from core.parser import ConfigParser
from core.config import HierarchicalConfig
from core.validator import ConfigValidator


def main():
    data = ConfigParser.parse_yaml("config.yaml")

    config = HierarchicalConfig(data)

    validated = ConfigValidator.validate(
        config._data
    )

    print("Configuration loaded successfully")
    print(validated.model_dump())


if __name__ == "__main__":
    main()
