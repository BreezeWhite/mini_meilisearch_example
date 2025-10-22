from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse
from index import search_meilisearch

PORT = 8000


class SearchHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"""
                <html><body>
                <form method="get" action="/search">
                    <input type="text" name="q" placeholder="Enter keyword">
                    <input type="submit" value="Search">
                </form>
                </body></html>
            """)
        elif parsed.path == "/search":
            params = parse_qs(parsed.query)
            q = params.get("q", [""])[0]
            results = search_meilisearch(q)
            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"<html><body>")
            self.wfile.write(f"<h2>Results for: {q}</h2>".encode())
            self.wfile.write(b"<ul>")
            for hit in results.get("hits", []):
                title = hit.get("title", "No Title")
                content = hit.get("content", "")[:200]
                link = hit.get("link", "")
                date = hit.get("date", "")
                self.wfile.write(
                    f'<li><a href="{link}" target="_blank"><b>{title}</b></a> - {date}<br>{content}...</li><br>'.encode()
                )
            self.wfile.write(b"</ul>")
            self.wfile.write(b'<a href="/">Back</a>')
            self.wfile.write(b"</body></html>")
        else:
            self.send_error(404)


if __name__ == "__main__":
    print(f"Serving on http://localhost:{PORT}")
    httpd = HTTPServer(("", PORT), SearchHandler)
    httpd.serve_forever()
