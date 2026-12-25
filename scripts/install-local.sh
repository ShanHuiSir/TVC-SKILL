#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILL_NAME="tvc-skill"
SKILLS_ROOT="${HOME}/.gemini/config/skills"
TARGET_LINK="${SKILLS_ROOT}/${SKILL_NAME}"

mkdir -p "${SKILLS_ROOT}"

if [ -L "${TARGET_LINK}" ]; then
  rm -f "${TARGET_LINK}"
elif [ -e "${TARGET_LINK}" ]; then
  BACKUP_PATH="${TARGET_LINK}.bak.$(date +%Y%m%d%H%M%S)"
  mv "${TARGET_LINK}" "${BACKUP_PATH}"
  echo "[install-local] Existing directory backed up to: ${BACKUP_PATH}"
fi

ln -s "${REPO_DIR}" "${TARGET_LINK}"
echo "[install-local] Linked ${TARGET_LINK} -> ${REPO_DIR}"
ls -la "${TARGET_LINK}"

if [ "${1:-}" = "--also-agents" ]; then
  AGENTS_ROOT="${HOME}/.agents/skills"
  AGENTS_LINK="${AGENTS_ROOT}/${SKILL_NAME}"
  mkdir -p "${AGENTS_ROOT}"
  if [ -L "${AGENTS_LINK}" ]; then
    rm -f "${AGENTS_LINK}"
  elif [ -e "${AGENTS_LINK}" ]; then
    BACKUP_PATH="${AGENTS_LINK}.bak.$(date +%Y%m%d%H%M%S)"
    mv "${AGENTS_LINK}" "${BACKUP_PATH}"
  fi
  ln -s "${REPO_DIR}" "${AGENTS_LINK}"
  echo "[install-local] Also linked ${AGENTS_LINK} -> ${REPO_DIR}"
fi
