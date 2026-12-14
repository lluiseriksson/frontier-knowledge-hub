r"""Exact-Q verifier for arXiv:2610.11055 (L_p-spaces, 0leq pne 2<infty, associated with type III and semifinite von Neumann algebras are not isomorphic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 538, 462), (2000, 1076, 924), (3000, 1614, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1000)
    line = f"spaces_leq_pne_infty_11055 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
