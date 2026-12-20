"""Fuel price API: GET /stations and GET /stations?city=Lagos"""
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

DATA = json.loads((Path(__file__).parent / "stations.json").read_text(encoding="utf-8"))


def find_stations(city=None):
    if not city:
        return DATA
    return [s for s in DATA if s["city"].lower() == city.lower()]


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlparse(self.path)
        if url.path != "/stations":
            self.send_error(404)
            return
        city = parse_qs(url.query).get("city", [None])[0]
        body = json.dumps(find_stations(city)).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    port = int(os.environ.get("API_PORT", 8001))
    print(f"fuel API on http://127.0.0.1:{port}/stations", flush=True)
    HTTPServer(("127.0.0.1", port), Handler).serve_forever()
