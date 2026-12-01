"""Local JSON REST API for the educational stress calculator."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from stress_analyzer import analyze_stress


class Handler(BaseHTTPRequestHandler):
    def send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != "/analyze":
            self.send_json(404, {"error": "Use POST /analyze."})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > 16384:
                self.send_json(400, {"error": "Body must be 1 to 16384 bytes."})
                return
            data = json.loads(self.rfile.read(length))
            required = {"force_n", "area_mm2", "allowable_stress_mpa"}
            if not isinstance(data, dict) or set(data) != required:
                self.send_json(400, {"error": "JSON object must contain exactly force_n, area_mm2, allowable_stress_mpa."})
                return
            result = analyze_stress(data["force_n"], data["area_mm2"], data["allowable_stress_mpa"])
            self.send_json(200, result)
        except (json.JSONDecodeError, UnicodeDecodeError):
            self.send_json(400, {"error": "Malformed JSON."})
        except (TypeError, ValueError) as exc:
            self.send_json(400, {"error": str(exc)})

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args))


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8000), Handler)
    print("Listening at http://127.0.0.1:8000")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
