import os
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
os.chdir(os.path.dirname(os.path.abspath(__file__)))
ThreadingHTTPServer(('0.0.0.0', int(os.environ.get('PORT', 8000))), SimpleHTTPRequestHandler).serve_forever()
