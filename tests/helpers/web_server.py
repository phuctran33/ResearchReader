"""Shut the test backend down before removing its temporary library."""
import json
from urllib.request import Request, urlopen


def stop_server(server, url):
    try:
        if server.poll() is None and url:
            with urlopen(url + '/api/library', timeout=5) as response:
                token = json.load(response)['token']
            request = Request(url + '/api/shutdown', data=b'{}',
                              headers={'X-Token': token, 'Content-Type': 'application/json'})
            with urlopen(request, timeout=5):
                pass
            server.wait(timeout=10)
    finally:
        if server.poll() is None:
            server.terminate()
            server.wait(timeout=10)
        server.stdout.close()
