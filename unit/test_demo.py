import json
import subprocess
import sys
import time
import urllib.request
from pathlib import Path
import pytest

@pytest.fixture(scope='module')
def endpoint(tmp_path_factory):
    import os
    import socket
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', 0))
        port = sock.getsockname()[1]
    env = dict(os.environ, PORT=str(port), DEMO_DB=str(tmp_path_factory.mktemp('db') / 'test.sqlite'))
    process = subprocess.Popen([sys.executable, 'demo/server.py'], env=env)
    url = f'http://127.0.0.1:{port}'
    try:
        for _ in range(100):
            try:
                urllib.request.urlopen(url + '/health', timeout=1).close()
                break
            except OSError:
                time.sleep(.1)
        else:
            pytest.fail('Server not ready')
        yield url
    finally:
        process.terminate()
        process.wait(timeout=10)

def test_catalog(endpoint):
    with urllib.request.urlopen(endpoint + '/api/products') as response:
        assert len(json.load(response)) == 3

@pytest.mark.parametrize('query,count', [('hammer', 1), ('SAW', 1), ('missing', 0)])
def test_search(endpoint, query, count):
    with urllib.request.urlopen(endpoint + '/api/products?q=' + query) as response:
        assert len(json.load(response)) == count

def test_missing(endpoint):
    from urllib.error import HTTPError
    with pytest.raises(HTTPError) as error:
        urllib.request.urlopen(endpoint + '/api/products/999')
    assert error.value.code == 404
