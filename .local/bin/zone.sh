#!/usr/bin/bash -p

export ZONE="$(realpath -- "$(dirname -- "$(realpath -- "$BASH_SOURCE")")/../..")"

exec "$ZONE/.local/lib/zone/bin/zone" "$@"
