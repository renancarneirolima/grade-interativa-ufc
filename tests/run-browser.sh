#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
export PYTHONDONTWRITEBYTECODE=1
export UFC_TEST_BASE_URL="${UFC_TEST_BASE_URL:-http://127.0.0.1:8764}"
if ! curl -fsS "$UFC_TEST_BASE_URL" >/dev/null 2>&1; then
  python -m http.server 8764 --bind 127.0.0.1 >/dev/null 2>&1 &
  server_pid=$!
  trap 'kill "$server_pid" 2>/dev/null || true' EXIT
  for _ in {1..20}; do
    if curl -fsS "$UFC_TEST_BASE_URL" >/dev/null 2>&1; then break; fi
    sleep .2
  done
fi
for name in storage progress prereq semester catalog rules limit access free_limit detail_layout mechanical environmental civil renewable telecom metallurgy chemical biotech science_computing data_science biology_bsc biology_lic statistics physics_bsc physics_lic geography_bsc geography_lic geology math_bsc math_lic chemistry_bsc chemistry_lic agronomy ecological_economics fisheries zootechnics librarianship social_sciences_bsc social_sciences_lic history portuguese_letters spanish_letters english_letters german_portuguese spanish_portuguese french_portuguese english_portuguese italian_portuguese libras_lic cinema dance_bsc dance_lic fashion gastronomy journalism music advertising theatre philosophy_bsc philosophy_lic administration_day actuarial accounting economics finance secretariat medicine physiotherapy pharmacy dentistry nursing environmental_science oceanography law_day law_night pedagogy_day pedagogy_night physical_abi smd_day smd_night completed_hours course_search electrical food identity palettes readability banner_titles navigation drag home_progress; do
  python -u "tests/browser/$name.py"
done
