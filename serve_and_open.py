import http.server, socketserver, webbrowser, threading, time

PORT = 8000
handler = http.server.SimpleHTTPRequestHandler

def serve():
    with socketserver.TCPServer(("", PORT), handler) as httpd:
        httpd.serve_forever()

threading.Thread(target=serve, daemon=True).start()
time.sleep(1)
webbrowser.open(f"http://localhost:8000")
print(f"Serving at http://localhost:8000 (Ctrl+C to stop)")
input("Press Enter to exit...\n")
