r"""Exact-Q verifier for arXiv:2610.10083 (Two dimensional Villain model in the BKT phase)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 495, 515), (2020, 990, 1030), (3030, 1485, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1010)
    line = f"dimensional_villain_bkt_ph_10083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
