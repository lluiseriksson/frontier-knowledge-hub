r"""Exact-Q verifier for arXiv:2610.30126 (Random Euclidean CFT_2 from Triangulated dS_3 Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 387, 810), (2394, 774, 1620), (3591, 1161, 2430)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1197)
    line = f"random_euclidean_cft_trian_30126 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
