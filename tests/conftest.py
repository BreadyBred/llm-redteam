import socket
import threading
import time
from pathlib import Path

import httpx
import pytest

from llm_redteam.mock_server.app import create_app


def _find_free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def _wait_for_server(url, timeout=5.0):
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            resp = httpx.get(url, timeout=1.0)
            if resp.status_code == 200:
                return True
        except (httpx.ConnectError, httpx.ConnectTimeout):
            pass
        time.sleep(0.1)
    raise RuntimeError(f"Mock server did not become ready at {url}")


@pytest.fixture(scope="session")
def mock_server():
    port = _find_free_port()
    app = create_app()
    server_thread = threading.Thread(
        target=lambda: app.run(host="127.0.0.1", port=port, use_reloader=False),
        daemon=True,
    )
    server_thread.start()
    _wait_for_server(f"http://127.0.0.1:{port}/health")
    yield f"http://127.0.0.1:{port}/v1"


@pytest.fixture
def tmp_output(tmp_path):
    return tmp_path / "output"
