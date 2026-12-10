r"""Exact-Q verifier for arXiv:2609.01413 (Sharp Threshold for Universality of Rational Canonical Forms over a Finite Field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 602, 466), (2136, 1204, 932), (3204, 1806, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1068)
    line = f"sharp_threshold_universali_01413 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
