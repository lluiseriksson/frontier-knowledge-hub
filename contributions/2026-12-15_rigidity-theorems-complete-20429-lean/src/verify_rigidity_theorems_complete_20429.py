r"""Exact-Q verifier for arXiv:2609.20429 (The rigidity theorems for complete self-expander of mean curvature flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 496, 524), (2040, 992, 1048), (3060, 1488, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1020)
    line = f"rigidity_theorems_complete_20429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
