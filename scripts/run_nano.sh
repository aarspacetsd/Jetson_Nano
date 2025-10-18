#!/usr/bin/env bash
set -e
cd "$(dirname "$0")/.."
# (opsional) naikkan mode performa
sudo nvpmodel -m 0 || true
sudo jetson_clocks || true
docker-compose -f docker/compose.nano.yml up --build

