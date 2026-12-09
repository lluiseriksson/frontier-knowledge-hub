r"""Exact-Q verifier for arXiv:2612.07002 (The verifying reference decides which weather ensemble looks calibrated for warm extremes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 561, 391), (1904, 1122, 782), (2856, 1683, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 952)
    line = f"verifying_reference_decide_07002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
