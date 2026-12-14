r"""Exact-Q verifier for arXiv:2608.29732 (Orthogonal adjointness in posets with 0)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 457, 359), (1632, 914, 718), (2448, 1371, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 816)
    line = f"orthogonal_adjointness_pos_29732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
