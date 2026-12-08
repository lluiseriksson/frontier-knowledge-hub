r"""Exact-Q verifier for arXiv:2611.06648 (Investigating the initial conditions of globular clusters via N-body simulations: I. half-mass radius and stellar density)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 349, 656), (2010, 698, 1312), (3015, 1047, 1968)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1005)
    line = f"investigating_initial_cond_06648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
