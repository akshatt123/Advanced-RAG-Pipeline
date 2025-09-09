import argparse
import os
import sys

from dotenv import load_dotenv

# Ensure project root on path for direct execution
PROJECT_ROOT = os.path.abspath(os.path.dirname(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

load_dotenv()


def command_ingest() -> None:
    from ingestion.pipeline import run_ingestion_pipeline

    run_ingestion_pipeline()


def command_serve(host: str, port: int, reload: bool) -> None:
    import uvicorn

    uvicorn.run("app.main:app", host=host, port=port, reload=reload)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Advanced RAG System CLI"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # ingest
    ingest_parser = subparsers.add_parser(
        "ingest", help="Run the ingestion pipeline to build/update the vector store"
    )
    ingest_parser.set_defaults(func=lambda args: command_ingest())

    # serve
    serve_parser = subparsers.add_parser(
        "serve", help="Start the FastAPI server"
    )
    serve_parser.add_argument("--host", default="127.0.0.1")
    serve_parser.add_argument("--port", type=int, default=8000)
    serve_parser.add_argument("--reload", action="store_true")
    serve_parser.set_defaults(
        func=lambda args: command_serve(args.host, args.port, args.reload)
    )

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
