from pydantic import BaseModel
from typing import Dict, Any


class AppConfigSchema(BaseModel):
    app_name: str
    version: str
    debug: bool
    database: Dict[str, Any]


class ConfigValidator:
    @staticmethod
    def validate(data: dict):
        return AppConfigSchema(**data)
