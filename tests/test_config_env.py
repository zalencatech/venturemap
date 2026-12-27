import importlib

from src import config


def test_api_address_can_be_changed_from_the_environment(monkeypatch):
    monkeypatch.setenv("WORLD_BANK_API_URL", "https://example.test/v2")
    importlib.reload(config)
    assert config.API_BASE_URL == "https://example.test/v2"
    assert config.SOURCE_URL == "https://example.test/v2/"


def test_default_address_is_the_world_bank(monkeypatch):
    monkeypatch.delenv("WORLD_BANK_API_URL", raising=False)
    importlib.reload(config)
    assert config.API_BASE_URL.startswith("https://api.worldbank.org")
