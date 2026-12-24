from http.server import SimpleHTTPRequestHandler, HTTPServer

if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8000), SimpleHTTPRequestHandler)
    print("Serving on port 8000...")
    server.serve_forever()
