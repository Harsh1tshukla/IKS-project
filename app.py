import os
import sys
import subprocess
import threading
import webbrowser
import http.server
import socketserver
import time


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")
BACKEND_PORT = 8000
FRONTEND_PORT = 3000


def serve_frontend():
    os.chdir(FRONTEND_DIR)
    handler = http.server.SimpleHTTPRequestHandler
    with socketserver.TCPServer(("0.0.0.0", FRONTEND_PORT), handler) as httpd:
        print(f"Frontend available at http://localhost:{FRONTEND_PORT}/index.html")
        httpd.serve_forever()


def start_backend():
    # Start backend with uvicorn in a subprocess using the current python executable.
    # Run from the `backend` directory so `app` package imports resolve.
    backend_cwd = os.path.join(BASE_DIR, "backend")
    cmd = [sys.executable, "-m", "uvicorn", "main:app", "--host", "127.0.0.1", "--port", str(BACKEND_PORT)]
    print("Starting backend in", backend_cwd, ":", " ".join(cmd))
    proc = subprocess.Popen(cmd, cwd=backend_cwd)
    return proc


def main():
    if not os.path.isdir(FRONTEND_DIR):
        print("Error: frontend folder not found:", FRONTEND_DIR)
        sys.exit(1)

    backend_proc = start_backend()

    t = threading.Thread(target=serve_frontend, daemon=True)
    t.start()

    # Give servers a moment to start then open browser
    time.sleep(1)
    try:
        webbrowser.open(f"http://localhost:{FRONTEND_PORT}/index.html")
    except Exception:
        pass

    print("Backend API: http://localhost:%s/api/docs" % BACKEND_PORT)

    try:
        while True:
            time.sleep(1)
            if backend_proc.poll() is not None:
                print("Backend process exited.")
                break
    except KeyboardInterrupt:
        print("Shutting down...")
    finally:
        try:
            backend_proc.terminate()
        except Exception:
            pass


if __name__ == "__main__":
    main()
