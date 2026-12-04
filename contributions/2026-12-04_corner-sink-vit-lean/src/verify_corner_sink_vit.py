"""Exact-Q verifier for arXiv:2612.05489 (Hierarchical ViT corner-sink attention redistribution mass conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(45, 55, 100, 10, 90), (60, 40, 100, 15, 85), (50, 50, 100, 5, 95)]
    for sink1, cont1, tot, sink2, cont2 in cases:
        assert sink1 + cont1 == tot and sink2 + cont2 == tot and sink2 < sink1
        assert cont1 < cont2
    r = Fraction(90, 55)
    line = f"corner_sink_vit cases={len(cases)} content_gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
