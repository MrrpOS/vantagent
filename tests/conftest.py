from dotenv import load_dotenv
from pathlib import Path


def pytest_configure(config):
    load_dotenv(".env.test", override=True)
    Path("audio").mkdir(parents=True, exist_ok=True)
