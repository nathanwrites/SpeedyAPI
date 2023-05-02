from __future__ import annotations

import argparse
from pathlib import Path

from .loader import load_endpoints
from .server import run


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Run a simple config-driven API.")
    parser.add_argument(
        "config",
        type=str,
        help="Path to the yaml file that describes endpoints.",
    )
    parser.add_argument("--host", type=str, default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8080)

    args = parser.parse_args(argv)

    config_path = Path(args.config)
    endpoints = load_endpoints(config_path)
    run(endpoints, host=args.host, port=args.port)


if __name__ == "__main__":
    main()

