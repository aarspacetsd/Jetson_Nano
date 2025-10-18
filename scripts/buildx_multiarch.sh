#!/usr/bin/env bash
set -e
# Pastikan sudah login ke registry: docker login

# 1) buat builder buildx (sekali saja)
docker buildx create --use || true

# 2) build & push multi-arch
#    - Untuk amd64: pakai Dockerfile.dev
#    - Untuk arm64 (Nano): pakai Dockerfile.nano
# Kita manfaatkan "target" berbeda dgn --file dua kali (build terpisah) lalu push ke tag yang sama.

# Build amd64
docker buildx build \
  --platform linux/amd64 \
  -t yourrepo/eye-gesture:latest-amd64 \
  -f docker/Dockerfile.dev \
  --push .

# Build arm64
docker buildx build \
  --platform linux/arm64 \
  -t yourrepo/eye-gesture:latest-arm64 \
  -f docker/Dockerfile.nano \
  --push .

# 3) buat manifest (gabungkan jadi satu tag 'latest')
docker manifest create yourrepo/eye-gesture:latest \
  --amend yourrepo/eye-gesture:latest-amd64 \
  --amend yourrepo/eye-gesture:latest-arm64

docker manifest push yourrepo/eye-gesture:latest

echo "✅ Selesai. Tarik image yang sama di laptop & Nano:"
echo "docker pull yourrepo/eye-gesture:latest"

