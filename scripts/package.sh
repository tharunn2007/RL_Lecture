#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p dist
git archive --format=zip -o dist/Frost-Lake-Students.zip HEAD Students
git archive --format=zip -o dist/Frost-Lake-Workshop.zip --prefix=reinforcement-learning/ HEAD
git archive --format=zip -o dist/frost-lake-coach.zip HEAD:Students frost-lake-coach
