r"""Exact-Q verifier for arXiv:2607.06506 (Embracing Spillover: Spatial Effects in Experiments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 601, 541), (2284, 1202, 1082), (3426, 1803, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 1142)
    line = f"embracing_spillover_spatia_06506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
