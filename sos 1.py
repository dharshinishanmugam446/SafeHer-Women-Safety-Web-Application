"""
SafeHer App Launcher
====================
Run this script in VS Code to open the SafeHer Women Safety App in your browser.

HOW TO USE:
  1. Place this file in the SAME folder as safeher_v2.html
  2. Open VS Code Terminal: View → Terminal  (or Ctrl + `)
  3. Run: python run_safeher.py
"""

import os
import sys
import http.server
import socketserver
import webbrowser
import threading
import time

# ── CONFIG ──────────────────────────────────────────────
PORT = 8080
HTML_FILE = "safeher_v2.html"
# ────────────────────────────────────────────────────────

def check_file():
    """Make sure the HTML file exists in the same folder."""
    if not os.path.exists(HTML_FILE):
        print(f"\n❌ ERROR: '{HTML_FILE}' not found!")
        print(f"   Make sure '{HTML_FILE}' is in the SAME folder as this script.")
        print(f"   Current folder: {os.getcwd()}\n")
        sys.exit(1)

def open_browser():
    """Wait a moment, then open the app in the default browser."""
    time.sleep(1.2)
    url = f"http://localhost:{PORT}/{HTML_FILE}"
    print(f"\n🌐 Opening SafeHer in your browser...")
    print(f"   URL: {url}\n")
    webbrowser.open(url)

def start_server():
    """Start a local HTTP server in the current directory."""
    handler = http.server.SimpleHTTPRequestHandler

    # Suppress default server log noise
    class QuietHandler(handler):
        def log_message(self, format, *args):
            pass  # Comment this line to see server logs

    with socketserver.TCPServer(("", PORT), QuietHandler) as httpd:
        print(f"✅ Server running at http://localhost:{PORT}")
        print(f"   Serving: {os.getcwd()}")
        print(f"\n   Press Ctrl+C to stop the server.\n")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n🛑 Server stopped. Goodbye!")

def main():
    print("=" * 50)
    print("  🚨 SafeHer — Women Safety App Launcher")
    print("=" * 50)

    # Step 1: Check HTML file exists
    check_file()
    print(f"\n✓ Found: {HTML_FILE}")

    # Step 2: Open browser in a background thread
    browser_thread = threading.Thread(target=open_browser, daemon=True)
    browser_thread.start()

    # Step 3: Start server (blocks here until Ctrl+C)
    start_server()

if __name__ == "__main__":
    main()
