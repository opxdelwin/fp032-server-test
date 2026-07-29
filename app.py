from flask import Flask, request, jsonify
import json

app = Flask(__name__)


@app.route(
    "/",
    defaults={"path": ""},
    methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS", "HEAD"],
)
@app.route(
    "/<path:path>",
    methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS", "HEAD"],
)
def catch_all(path):
    try:
        body = request.get_data(as_text=True)
    except Exception:
        body = None

    try:
        json_body = request.get_json(silent=True, force=False)
    except Exception:
        json_body = None

    data = {
        "method": request.method,
        "path": "/" + path,
        "full_url": request.url,
        "scheme": request.scheme,
        "host": request.host,
        "remote_addr": request.remote_addr,
        "query_string": request.query_string.decode("utf-8"),
        "args": request.args.to_dict(flat=False),
        "headers": dict(request.headers),
        "cookies": request.cookies,
        "form": request.form.to_dict(flat=False),
        "files": list(request.files.keys()),
        "json": json_body,
        "body": body,
    }

    print(json.dumps(data, indent=2, default=str))

    return jsonify(data)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
