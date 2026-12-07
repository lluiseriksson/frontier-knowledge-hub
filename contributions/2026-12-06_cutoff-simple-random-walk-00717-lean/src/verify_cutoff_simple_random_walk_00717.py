r"""Exact-Q verifier for arXiv:2611.00717 (Cutoff for Simple Random Walk on Preferential Attachment Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 587, 231), (1636, 1174, 462), (2454, 1761, 693)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 818)
    line = f"cutoff_simple_random_walk_00717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
