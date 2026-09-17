#!/usr/bin/env sh
set -eu

script_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
root_dir=$(CDPATH= cd -- "$script_dir/.." && pwd)
env_file=${RUN_ENV_FILE:-"$script_dir/.env"}

fail() { printf '%s\n' "Configuration error: $*" >&2; exit 2; }
[ -f "$env_file" ] || fail "missing $env_file; copy run/.env.example to run/.env and configure it"
# shellcheck disable=SC1090
. "$env_file"
[ -n "${PROJECT_RUN_COMMAND:-}" ] || fail "PROJECT_RUN_COMMAND must be set in $env_file"
case "$PROJECT_RUN_COMMAND" in *'__PROJECT_'*|*'<'*'>'*) fail "replace placeholder values in $env_file" ;; esac
command -v uv >/dev/null 2>&1 || fail "uv is required; install it before running this project"

cd "$root_dir"
exec sh -c "$PROJECT_RUN_COMMAND"
