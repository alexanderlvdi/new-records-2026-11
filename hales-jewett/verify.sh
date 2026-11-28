#!/bin/sh
set -e
cd "$(dirname "$0")"
python3 check_hj.py certificates.json
