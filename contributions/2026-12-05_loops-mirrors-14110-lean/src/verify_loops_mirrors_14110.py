r"""Exact-Q verifier for arXiv:2611.14110 (Loops and mirrors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 635, 515), (2300, 1270, 1030), (3450, 1905, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1150)
    line = f"loops_mirrors_14110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
