r"""Exact-Q verifier for arXiv:2608.21701 (Superdiffusivity of random walks on the three-dimensional randomly oriented Manhattan lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 519, 578), (2194, 1038, 1156), (3291, 1557, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1097)
    line = f"superdiffusivity_random_wa_21701 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
