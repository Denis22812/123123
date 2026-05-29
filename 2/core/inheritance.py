from core.merge import deep_merge


class InheritanceResolver:
    def __init__(self):
        self._visited = set()

    def resolve(self, config_name: str, storage: dict):
        if config_name in self._visited:
            raise ValueError(
                f"Cyclic inheritance detected: {config_name}"
            )

        self._visited.add(config_name)

        config = storage[config_name]

        parent_name = config.get("extends")

        if not parent_name:
            return config

        parent = self.resolve(parent_name, storage)

        return deep_merge(parent, config)
