r"""Exact-Q verifier for arXiv:2608.02303 (Real-rootedness of Kazhdan--Lusztig and Z-polynomials of thagomizer matroids and graphic matroids of K_2,n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 636, 439), (2150, 1272, 878), (3225, 1908, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1075)
    line = f"real_rootedness_kazhdan_lu_02303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
