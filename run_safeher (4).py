"""
SafeHer v2 — App Launcher
==========================
Starts a local server and opens the SafeHer Women Safety App in your browser.

HOW TO USE:
  1. Place this file in the SAME folder as safeher_v2.html
  2. Open a terminal (in VS Code: View → Terminal, or press Ctrl + `)
  3. Run:   python run_safeher.py
  4. The app opens automatically at http://localhost:8080
  5. To stop: press Ctrl + C in the terminal
"""

import os
import sys
import http.server
import socketserver
import webbrowser
import threading
import time

# ── CONFIG ──────────────────────────────────────────────
PORT      = 8080
HTML_FILE = "safeher_v2.html"   # Must be in the same folder as this script
# ────────────────────────────────────────────────────────


def check_file():
    """Verify safeher_v2.html exists next to this script."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)                # Always serve from the script's folder

    if not os.path.exists(HTML_FILE):
        print(f"\n❌  ERROR: '{HTML_FILE}' not found in:")
        print(f"    {script_dir}")
        print(f"\n   Make sure safeher_v2.html is in the SAME folder as run_safeher.py\n")
        input("Press Enter to exit...")
        sys.exit(1)

    print(f"✓  Found: {HTML_FILE}")
    print(f"   Folder: {script_dir}")


def open_browser():
    """Open the app in the default browser after a short delay."""
    time.sleep(1.5)
    url = f"http://localhost:{PORT}/{HTML_FILE}"
    print(f"\n🌐 Opening SafeHer in your browser...")
    print(f"   {url}\n")
    webbrowser.open(url)


def start_server():
    """Serve the current directory on PORT."""

    class QuietHandler(http.server.SimpleHTTPRequestHandler):
        """HTTP handler that suppresses per-request log spam."""
        def log_message(self, format, *args):
            pass   # Comment this line out if you want to see request logs

    # Allow quick restart without 'Address already in use' errors
    socketserver.TCPServer.allow_reuse_address = True

    try:
        with socketserver.TCPServer(("", PORT), QuietHandler) as httpd:
            print(f"✅  Server running at  http://localhost:{PORT}")
            print(f"    Press Ctrl+C to stop.\n")
            httpd.serve_forever()

    except OSError as e:
        if "Address already in use" in str(e):
            print(f"\n⚠️   Port {PORT} is already in use.")
            print(f"    Either another server is running, or try a different port.")
            print(f"    Edit PORT in this script and try again.\n")
        else:
            print(f"\n❌  Server error: {e}\n")
        input("Press Enter to exit...")
        sys.exit(1)

    except KeyboardInterrupt:
        print("\n\n🛑  Server stopped. Goodbye!\n")


def main():
    print("=" * 52)
    print("  🚨  SafeHer v2 — Women Safety App Launcher")
    print("=" * 52)

    check_file()

    # Open browser in background thread (non-blocking)
    threading.Thread(target=open_browser, daemon=True).start()

    # Start server (blocks here until Ctrl+C)
    start_server()


if __name__ == "__main__":
    main()
