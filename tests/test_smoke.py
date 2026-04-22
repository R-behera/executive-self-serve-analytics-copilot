from src.app.main import app


def test_title():
    assert app.title == 'Executive Self-Serve Analytics Copilot'
