#!/usr/bin/env bash
set -e

ME=$(basename "$0")
MY_DIR=$(dirname "$0")
DAY=$1
YEAR=${2:-$(date "+%Y")}

if [ "${DAY}" == "" ]; then
    echo "usage: ${ME} day [year]" 1>&2
    exit 1
fi

DAY_2D=$(printf '%02d' ${DAY})

PROJECT="${YEAR}-${DAY_2D}"
PROJECT_DIR="${MY_DIR}/${YEAR}/${PROJECT}"

mkdir -p "${PROJECT_DIR}"
"${MY_DIR}/aoc-input.sh" "${DAY}" "${YEAR}" > "${PROJECT_DIR}/input.txt"

cp "${MY_DIR}"/template/* "${PROJECT_DIR}"

(cd "${PROJECT_DIR}" && emacsclient --no-wait *.py)
AOC_PATH=$(python3 -c 'import os, sys; print(os.path.relpath(sys.argv[1]))' "${PROJECT_DIR}/aoc.py")
printf '%s\n' "${AOC_PATH}"
if command -v pbcopy >/dev/null; then
    printf '%s' "${AOC_PATH}" | pbcopy
fi
