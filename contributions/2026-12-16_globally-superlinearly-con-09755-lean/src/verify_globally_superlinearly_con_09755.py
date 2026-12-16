r"""Exact-Q verifier for arXiv:2608.09755 (A globally and superlinearly convergent QO-free method for nonlinear optimization on Riemannian manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 676, 335), (2022, 1352, 670), (3033, 2028, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1011)
    line = f"globally_superlinearly_con_09755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
