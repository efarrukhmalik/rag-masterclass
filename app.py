"""Launch the RAG Masterclass companion on this computer."""

import argparse
import sys
import threading
import webbrowser


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-browser", action="store_true")
    parser.add_argument("--port", type=int, default=0, help="0 chooses an available port")
    args = parser.parse_args()
    if not 0 <= args.port <= 65535:
        parser.error("Use a port from 0 to 65535.")
    if sys.version_info < (3, 12):
        parser.error("Install Python 3.12 or newer from https://www.python.org/downloads/.")

    from companion.web import create_server

    with create_server(args.port) as server:
        url = f"http://127.0.0.1:{server.server_port}/"
        print(f"RAG Masterclass is running at {url}", flush=True)
        print("If the browser does not open, visit that address. Press Ctrl+C to stop.")
        if not args.no_browser:
            threading.Thread(target=webbrowser.open, args=(url,), daemon=True).start()
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            return


if __name__ == "__main__":
    main()
