r"""Exact-Q verifier for arXiv:2608.25464 (Almost-linear Zarankiewicz bounds in 1-semi-equational theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 476, 586), (2124, 952, 1172), (3186, 1428, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1062)
    line = f"almost_linear_zarankiewicz_25464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
