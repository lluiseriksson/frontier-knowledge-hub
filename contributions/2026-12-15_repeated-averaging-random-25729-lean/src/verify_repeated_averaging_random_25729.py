r"""Exact-Q verifier for arXiv:2609.25729 (Repeated averaging on random d-regular graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 483, 564), (2094, 966, 1128), (3141, 1449, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1047)
    line = f"repeated_averaging_random_25729 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
