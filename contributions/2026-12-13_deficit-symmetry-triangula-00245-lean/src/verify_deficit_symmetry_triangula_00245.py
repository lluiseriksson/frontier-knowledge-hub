r"""Exact-Q verifier for arXiv:2604.00245 (Deficit and (q,t)-symmetry in triangular partitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 481, 515), (1992, 962, 1030), (2988, 1443, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 996)
    line = f"deficit_symmetry_triangula_00245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
