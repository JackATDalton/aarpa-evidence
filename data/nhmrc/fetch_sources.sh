#!/usr/bin/env bash
# Download the AAMRI reports that reproduce NHMRC's national Investigator Grant
# tables, and verify them against pinned SHA-256 checksums.
#
# Usage: bash fetch_sources.sh [DEST_DIR]   (default: ./sources)
set -euo pipefail

DEST="${1:-sources}"
mkdir -p "$DEST"

fetch() {
  local url="$1" name="$2" sha="$3"
  if [ ! -f "$DEST/$name" ]; then
    echo "Downloading $name"
    curl -fsSL -o "$DEST/$name" "$url"
  fi
  echo "$sha  $DEST/$name" | shasum -a 256 -c -
}

# AAMRI (2024). 2023 NHMRC grant outcomes for the medical research sector.
# Table 2 gives national applications/funded by level for the 2019, 2020, 2021 and 2023 rounds.
fetch "https://aamri.org.au/wp-content/uploads/2024/07/AAMRI-Analysis-2023-NHMRC-outcomes-for-MRI-sector.pdf" \
      "AAMRI-2023-NHMRC-outcomes.pdf" \
      "4cdf0b8927719a72fca0a5dee56401af1fdfd17ae85c982b90b619f4c9790e46"

# AAMRI (2025). 2024 NHMRC grant outcomes for the medical research sector.
# Table 2 gives national applications/funded by level for the 2021, 2023 and 2024 rounds;
# Table 3 gives national funding awarded by level for 2024.
fetch "https://aamri.org.au/wp-content/uploads/2025/12/AAMRI-Analysis-2024-NHMRC-outcomes-FINAL.pdf" \
      "AAMRI-2024-NHMRC-outcomes.pdf" \
      "abf450de1f46ec953777fd424f4ff6541314361cd302c83779e9bd9799764a14"
