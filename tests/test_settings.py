from loan_default.settings import settings


def test_settings_load() -> None:
    assert settings.app_name == "Loan Default Service"
    assert settings.api_port == 8000
    assert settings.random_seed == 42
    assert settings.log_level == "INFO"
