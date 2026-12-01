import http.server, socketserver, os, json
PORT = 8080
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        print("MANGA GAYA:", self.path)
    def do_POST(self):
        if self.path=='/save':
            l=int(self.headers.get('Content-Length',0)); data=json.loads(self.rfile.read(l))
            open('version.json','w').write(json.dumps(data))
            self.send_response(200); self.send_header('Access-Control-Allow-Origin','*'); self.end_headers(); self.wfile.write(b'ok'); return
        return super().do_POST()
    def do_GET(self):
        if self.path == '/' or self.path.startswith('/?'):
            self.path = '/index.html'
        # ? wala hissa hatao - jaise ?resetlang=1
        if '?' in self.path:
            self.path = self.path.split('?')[0]
        return super().do_GET()
    def guess_type(self, path):
        if path.endswith('.apk'):
            return 'application/vnd.android.package-archive'
        return super().guess_type(path)

os.chdir(os.path.dirname(os.path.abspath(__file__)))
with socketserver.TCPServer(("0.0.0.0", PORT), H) as httpd:
    print(f"Serving on http://localhost:{PORT}")
    httpd.serve_forever()
