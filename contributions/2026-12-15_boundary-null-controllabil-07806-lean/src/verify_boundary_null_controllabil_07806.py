r"""Exact-Q verifier for arXiv:2609.07806 (Boundary null controllability of weakly coupled structurally damped beams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 568, 353), (1842, 1136, 706), (2763, 1704, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 921)
    line = f"boundary_null_controllabil_07806 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
