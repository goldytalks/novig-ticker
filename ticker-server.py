#!/usr/bin/env python3
"""
Simple HTTP server with ticker data saving capability
Serves files AND handles POST requests to save ticker data
"""

import json
import os
from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.parse import parse_qs
import threading
import time

class TickerHTTPRequestHandler(SimpleHTTPRequestHandler):
    def end_headers(self):
        # Add CORS headers
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()
    
    def do_OPTIONS(self):
        # Handle preflight requests
        self.send_response(200)
        self.end_headers()
    
    def do_POST(self):
        if self.path == '/save-ticker-data':
            try:
                # Get content length
                content_length = int(self.headers['Content-Length'])
                
                # Read the POST data
                post_data = self.rfile.read(content_length)
                
                # Parse JSON data
                data = json.loads(post_data.decode('utf-8'))
                
                # Save to ticker-data.json
                with open('ticker-data.json', 'w') as f:
                    json.dump(data, f, indent=2)
                
                # Send success response
                response = {'status': 'success', 'message': 'Data saved to ticker-data.json'}
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps(response).encode())
                
                print(f"[Server] ✅ Saved ticker data with {len(data.get('content', ''))} characters")
                
            except Exception as e:
                # Send error response
                response = {'status': 'error', 'message': str(e)}
                self.send_response(500)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps(response).encode())
                
                print(f"[Server] ❌ Error saving data: {e}")
        else:
            # Handle other POST requests normally
            super().do_POST()

def run_server(port=8095):
    """Run the HTTP server"""
    server_address = ('', port)
    httpd = HTTPServer(server_address, TickerHTTPRequestHandler)
    print(f"[Server] Starting ticker server on http://localhost:{port}")
    print(f"[Server] Controller: http://localhost:{port}/novig-ticker-controller.html")
    print(f"[Server] OBS Display: http://localhost:{port}/novig-ticker-obs-CONNECTED.html")
    print(f"[Server] Ready to save ticker data automatically!")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[Server] Shutting down...")
        httpd.shutdown()

if __name__ == '__main__':
    run_server()