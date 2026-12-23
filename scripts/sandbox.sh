# sandbox.sh - run a check in a container with no network and limited resources.
docker run --rm --network none \
  --memory 2g --cpus 2 --pids-limit 256 \
  --cap-drop ALL --security-opt no-new-privileges \
  --read-only --tmpfs /tmp \
  -v "$PWD":/work -w /work \
  python:3.12-slim python -m compileall -q .
