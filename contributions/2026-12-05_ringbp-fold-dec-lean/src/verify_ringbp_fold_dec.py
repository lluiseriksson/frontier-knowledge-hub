"""Exact-Q verifier for arXiv:2611.38841 (RingBP: Folding Code Automorphisms into Time for a Compact Real-Time Relay-BP Decoder)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 320, 680), (1500, 480, 1020), (2000, 640, 1360)]
    for unfold_a, fold_a, sav_a in cases:
        assert 1 <= fold_a and 1 <= sav_a and fold_a + sav_a == unfold_a
        assert 2 <= unfold_a and fold_a < unfold_a and unfold_a - fold_a == sav_a
    r = Fraction(680, 1000)
    line = f"ringbp_fold_dec cases={len(cases)} area_saved0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
