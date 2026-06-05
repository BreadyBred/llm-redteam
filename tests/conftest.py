import threading
import time
from pathlib import Path

import pytest

from llm_redteam.mock_server.app import create_app


@pytest.fixture(scope="session")
def mock_server():
    app = create_app()
    server_thread = threading.Thread(
        target=lambda: app.run(host="127.0.0.1", port=5199, use_reloader=False),
        daemon=True,
    )
    server_thread.start()
    time.sleep(0.5)
    yield "http://127.0.0.1:5199/v1"


@pytest.fixture
def tmp_output(tmp_path):
    return tmp_path / "output"
