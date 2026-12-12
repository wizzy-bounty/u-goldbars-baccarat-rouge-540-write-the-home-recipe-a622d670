import os

ENTRY = """Baccarat Rouge 540, inspired-by home blend (makes 5ml concentrate)
From a perfumery supplier buy aroma chemicals/essential oils. In a clean glass vial mix, in order: 1.5ml ambroxan 10% in DPG, 1.2ml Iso E Super (amberwood), 0.8ml Hedione (jasmine), 0.5ml ethyl maltol 10% (sugar cane), 0.3ml safranal 1% (saffron), 0.3ml cedarwood oil, 0.2ml fir balsam absolute, 0.1ml oakmoss 10%, 0.1ml ambergris accord. Total 5.0ml; the saffron-amberwood-balsam spine should smell warm, airy and sweet, never medicinal.
Cap, shake 30 seconds, macerate 14 days in a dark cupboard, shaking daily. Dilute 1ml concentrate with 4ml perfumer's alcohol (20% eau de parfum; scale 5ml + 20ml for a full bottle), rest 7 more days. It is settled when the alcohol edge is gone and saffron, jasmine and amber arrive together.
Patch-test first. Wear 2 sprays on chest/neck, not rubbed in. Store upright, cool and dark; use within 12 months."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
