from pathlib import Path

TEXT = "Kitchen Perfumery: inspired by Black Opium's public notes; original, not its proprietary formula.\n30.00g EDP, 18% concentrate: black coffee CO2 1.60g; vanilla CO2 1.20g; jasmine absolute 0.55g; orange blossom absolute 0.45g; cosmetic pear accord 0.35g; pink pepper oil 0.25g; patchouli oil 0.55g; cedarwood oil 0.45g; perfumer's alcohol 24.60g.\nCoffee leads vanilla 4:3, dry and bitter, no sugar/sweetener; vanilla only rounds the edges: deep gourmand, not cafe or dessert. Florals/pear lift (1.35g); patchouli/cedar ground it (1.00g) without swamping.\nWeigh on a 0.01g scale. Blend patchouli, cedar, vanilla, coffee; add jasmine, orange blossom, pear; pink pepper last. Rest sealed 48h, add alcohol slowly, bottle in amber glass, label/date.\nMacerate cool/dark 14 days, shake daily in week 1; cure 7 more days. Filter only if sediment forms.\nPatch-test a dab inside the elbow; wait 24h, skip if redness/itch. Check supplier allergen/IFRA limits. Avoid eyes/broken skin; flammable, never ingest.\n"

def main():
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(TEXT, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
