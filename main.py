#!/usr/bin/env python3
"""Sauvage-inspired DIY perfume recipe.

Writes one original inspired-by recipe to /output/entry.txt.
The recipe mimics Dior Sauvage from its public notes only:
Calabrian bergamot (top), Sichuan pepper, lavender, star anise
(heart), ambroxan and vanilla (base). It is an original formula,
not the commercial one.
"""

import os

RECIPE = """Sauvage-Inspired DIY Eau de Parfum - 20 ml, 15% strength.

CONCENTRATE (3.0 ml, 60 drops): bergamot Calabria EO 12 drops (0.60 ml); lavender EO 8 (0.40 ml); Sichuan pepper CO2 4 (0.20 ml); star anise EO 3 (0.15 ml); ambroxan 10% 12 (0.60 ml); vanilla absolute 10% 10 (0.50 ml); cedarwood EO 5 (0.25 ml); vetiver EO 3 (0.15 ml); pink pepper EO 3 (0.15 ml).

CARRIER: 17.0 ml perfumer's alcohol (190 proof, 95%) in a clean amber glass bottle.

MIX ORDER: stir ambroxan and vanilla into the alcohol, add heart oils (lavender, pepper, anise), then woods (cedarwood, vetiver, pink pepper), bergamot last. Cap, shake 30 seconds.

MACERATE: 4 weeks dark and cool; shake gently weekly. Chill 24 hours, filter through a coffee filter, rest 48 hours before wearing.

SAFETY: patch-test inner arm, wait 24 hours; alcohol is flammable, no open flame, ventilate well; bergamot is phototoxic, avoid sun on sprayed skin; store cool, dark, upright, away from children and pets; never ingest."""

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {OUTPUT_PATH} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
