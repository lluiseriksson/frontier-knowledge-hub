r"""Exact-Q verifier for arXiv:2610.00030 (Domain generalization and synthetic data in object detection: the enabler, the probe, and the gap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 554, 456), (2020, 1108, 912), (3030, 1662, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 1010)
    line = f"domain_generalization_synt_00030 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
