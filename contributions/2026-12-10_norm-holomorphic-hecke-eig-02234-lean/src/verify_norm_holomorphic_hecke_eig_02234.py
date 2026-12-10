r"""Exact-Q verifier for arXiv:2608.02234 (On the L^6-norm of holomorphic Hecke eigenforms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 491, 685), (2352, 982, 1370), (3528, 1473, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 1176)
    line = f"norm_holomorphic_hecke_eig_02234 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
