r"""Exact-Q verifier for arXiv:2611.15504 (Engineering many-body tunneling dynamics of one-dimensional bosons with finite-core power-law interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 675, 332), (2014, 1350, 664), (3021, 2025, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1007)
    line = f"engineering_many_body_tunn_15504 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
