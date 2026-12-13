import os
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
if __name__ == '__main__':
    ThreadingHTTPServer(('0.0.0.0', int(os.environ.get('PORT', '8765'))), SimpleHTTPRequestHandler).serve_forever()
