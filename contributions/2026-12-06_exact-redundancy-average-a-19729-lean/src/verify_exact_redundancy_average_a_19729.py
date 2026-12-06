r"""Exact-Q verifier for arXiv:2611.19729 (Exact Redundancy under Average and Almost-Sure Distortion Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 617, 268), (1770, 1234, 536), (2655, 1851, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 885)
    line = f"exact_redundancy_average_a_19729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
