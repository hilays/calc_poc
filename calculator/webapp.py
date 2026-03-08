import json
import socket
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

try:
    from .input_utils import parse_number
    from .operations import calculate, format_number
    from .scientific import evaluate_scientific_expression
    from .symbolic import evaluate_symbolic_expression
except ImportError:
    from input_utils import parse_number
    from operations import calculate, format_number
    from scientific import evaluate_scientific_expression
    from symbolic import evaluate_symbolic_expression


WEB_DIR = Path(__file__).resolve().parent.parent / "web"


def make_json_response(payload: dict) -> bytes:
    return json.dumps(payload).encode("utf-8")


def get_local_ip_address() -> str:
    probe_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        probe_socket.connect(("8.8.8.8", 80))
        return probe_socket.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        probe_socket.close()


def run_basic_calculation(first_raw: str, second_raw: str, operation: str) -> dict:
    first_number = parse_number(first_raw)
    second_number = parse_number(second_raw)
    result = calculate(first_number, second_number, operation)
    expression = (
        f"{format_number(first_number)} {operation} "
        f"{format_number(second_number)} = {format_number(result)}"
    )
    return {"result": expression}


def run_symbolic_calculation(expression_raw: str) -> dict:
    exact_result, approximate_result = evaluate_symbolic_expression(expression_raw)
    return {
        "result": f"{expression_raw.strip()} = {exact_result}",
        "details": approximate_result,
    }


def run_scientific_calculation(task: str, expression_raw: str, start_raw: str, end_raw: str) -> dict:
    start_value = float(parse_number(start_raw))
    end_value = float(parse_number(end_raw))
    result_line, detail_line = evaluate_scientific_expression(task, expression_raw.strip(), start_value, end_value)
    return {"result": result_line, "details": detail_line}


class CalculatorRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        target = "index.html" if self.path in {"/", ""} else self.path.lstrip("/")
        file_path = (WEB_DIR / target).resolve()

        if not str(file_path).startswith(str(WEB_DIR.resolve())) or not file_path.is_file():
            self.send_error(HTTPStatus.NOT_FOUND, "Not found")
            return

        content_type = "text/plain; charset=utf-8"
        if file_path.suffix == ".html":
            content_type = "text/html; charset=utf-8"
        elif file_path.suffix == ".css":
            content_type = "text/css; charset=utf-8"
        elif file_path.suffix == ".js":
            content_type = "application/javascript; charset=utf-8"
        elif file_path.suffix == ".webmanifest":
            content_type = "application/manifest+json; charset=utf-8"
        elif file_path.suffix == ".svg":
            content_type = "image/svg+xml"

        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", content_type)
        self.end_headers()
        self.wfile.write(file_path.read_bytes())

    def do_POST(self) -> None:
        if self.path not in {"/api/basic", "/api/expression", "/api/scientific"}:
            self.send_error(HTTPStatus.NOT_FOUND, "Not found")
            return

        content_length = int(self.headers.get("Content-Length", "0"))
        raw_body = self.rfile.read(content_length)

        try:
            payload = json.loads(raw_body.decode("utf-8"))
            if self.path == "/api/basic":
                response_payload = run_basic_calculation(
                    payload.get("first", ""),
                    payload.get("second", ""),
                    payload.get("operation", ""),
                )
            elif self.path == "/api/expression":
                response_payload = run_symbolic_calculation(payload.get("expression", ""))
            else:
                response_payload = run_scientific_calculation(
                    payload.get("task", ""),
                    payload.get("expression", ""),
                    payload.get("start", ""),
                    payload.get("end", ""),
                )
            status = HTTPStatus.OK
        except Exception as error:
            response_payload = {"error": str(error)}
            status = HTTPStatus.BAD_REQUEST

        encoded_payload = make_json_response(response_payload)
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(encoded_payload)))
        self.end_headers()
        self.wfile.write(encoded_payload)

    def log_message(self, format: str, *args) -> None:
        return


def main(host: str = "0.0.0.0", port: int = 8000) -> None:
    server = ThreadingHTTPServer((host, port), CalculatorRequestHandler)
    local_ip = get_local_ip_address()
    print(f"Calculator web app running at http://127.0.0.1:{port}")
    print(f"Wi-Fi access: http://{local_ip}:{port}")
    server.serve_forever()


if __name__ == "__main__":
    main()
