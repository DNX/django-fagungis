#!/bin/bash
# Run fagungis setup and deploy against a throwaway Ubuntu container and check
# that the demo Django project answers through nginx.
#
#   tests/server/run.sh               # Ubuntu 24.04
#   UBUNTU_VERSION=22.04 tests/server/run.sh
#
# Needs docker and fab-classic (pip install -e .). Set KEEP=1 to leave the
# container running afterwards.
set -euo pipefail

here=$(cd "$(dirname "$0")" && pwd)
repo_root=$(cd "$here/../.." && pwd)
ubuntu_version=${UBUNTU_VERSION:-24.04}
name=fagungis-test-${ubuntu_version//./}
export SSH_PORT=${SSH_PORT:-2222}
http_port=${HTTP_PORT:-8080}

work=$(mktemp -d)
cleanup() {
    if [ -z "${KEEP:-}" ]; then
        docker rm -f "$name" >/dev/null 2>&1 || true
    fi
    rm -rf "$work"
}
trap cleanup EXIT

ssh-keygen -q -t ed25519 -N '' -f "$work/id_ed25519"
export SSH_KEY=$work/id_ed25519
cp "$here/Dockerfile" "$work/"
docker build -q --build-arg UBUNTU_VERSION="$ubuntu_version" -t "$name" "$work" >/dev/null

docker rm -f "$name" >/dev/null 2>&1 || true
docker run -d --name "$name" -p "127.0.0.1:$SSH_PORT:22" -p "127.0.0.1:$http_port:80" "$name" >/dev/null

# The demo project goes in a bare git repo inside the container.
git -C "$work" init -q -b master demo
cp -r "$here/demo/." "$work/demo/"
git -C "$work/demo" add -A
git -C "$work/demo" -c user.name=test -c user.email=test@example.com commit -q -m 'Demo project'
git clone -q --bare "$work/demo" "$work/demo.git"
docker exec "$name" mkdir -p /srv/git
docker cp -q "$work/demo.git" "$name:/srv/git/demo.git"

for _ in $(seq 30); do
    ssh-keyscan -p "$SSH_PORT" 127.0.0.1 >/dev/null 2>&1 && break
    sleep 1
done

cd "$here"
export PYTHONPATH=$repo_root
fab --abort-on-prompts testserver setup
fab --abort-on-prompts testserver deploy

for _ in $(seq 30); do
    body=$(curl -fsS -H 'Host: demo.test' "http://127.0.0.1:$http_port/" 2>/dev/null) && break
    sleep 1
done
echo "nginx answered: ${body:-nothing}"
[ "${body:-}" = "Hello from fagungis" ]
static=$(curl -fsS -H 'Host: demo.test' "http://127.0.0.1:$http_port/site_media/static/hello.txt")
echo "nginx static: $static"
[ "$static" = "static ok" ]
echo OK
