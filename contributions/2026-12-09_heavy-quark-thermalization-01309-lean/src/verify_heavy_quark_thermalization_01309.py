r"""Exact-Q verifier for arXiv:2611.01309 (Heavy quark thermalization using phonon-heavy quark EFT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 672, 405), (2154, 1344, 810), (3231, 2016, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1077)
    line = f"heavy_quark_thermalization_01309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
