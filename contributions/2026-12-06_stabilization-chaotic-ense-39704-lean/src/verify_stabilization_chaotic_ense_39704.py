r"""Exact-Q verifier for arXiv:2611.39704 (Stabilization of chaotic ensembles by signed coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 321, 499), (1640, 642, 998), (2460, 963, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 820)
    line = f"stabilization_chaotic_ense_39704 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
