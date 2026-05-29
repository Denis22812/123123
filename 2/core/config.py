from core.merge import deep_merge


class HierarchicalConfig:
    def __init__(self, data=None, parent=None):
        self._data = data or {}
        self._parent = parent
        self._cache = {}

    def merge(self, other):
        merged = deep_merge(self._data, other._data)
        return HierarchicalConfig(merged)

    def get(self, key, default=None):
        return self._data.get(key, default)
