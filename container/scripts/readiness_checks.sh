#!/bin/bash

# Fail when vouch stops serving requests. /ping runs on the same event loop as
# every other endpoint, so a blocked loop makes this time out (PCD-11829).
exec python3 -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8558/ping', timeout=4)"
