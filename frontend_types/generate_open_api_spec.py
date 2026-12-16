"""Write the FastAPI app's OpenAPI spec to openapi.json (no server needed).

Run from the repo root:
    python -m frontend_types.generate_open_api_spec
"""

import json
import sys

from src.main import app

OUTPUT_PATH = "openapi.json"


def main(output_path: str = OUTPUT_PATH) -> None:
    spec = app.openapi()
    with open(output_path, "w") as f:
        json.dump(spec, f, indent=2)
    print(f"Wrote OpenAPI {spec['openapi']} spec to {output_path}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else OUTPUT_PATH)
