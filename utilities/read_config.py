import json
from pathlib import Path


class ConfigReader:
    """
    Reads configuration from config.json file
    """

    _config_data = None

    @classmethod
    def load_config(cls):
        if cls._config_data is None:
            config_path = Path(__file__).resolve().parents[1] / "config.json"

            with open(config_path, "r") as file:
                cls._config_data = json.load(file)

        return cls._config_data

    @classmethod
    def get_base_url(cls):
        return cls.load_config().get("base_url")

    @classmethod
    def get_browser(cls):
        return cls.load_config().get("browser")

    @classmethod
    def is_headless(cls):
        return cls.load_config().get("headless")

    @classmethod
    def get_slow_mo(cls):
        return cls.load_config().get("slow_mo")

    @classmethod
    def get_timeout(cls):
        return cls.load_config().get("timeout")

    @classmethod
    def get_viewport(cls):
        return cls.load_config().get("viewport")

    @classmethod
    def get_screenshot_flag(cls):
        return cls.load_config().get("screenshot_on_failure")

    @classmethod
    def get_search_keyword(cls):
        return cls.load_config().get("search_keyword")