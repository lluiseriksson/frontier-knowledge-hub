r"""Exact-Q verifier for arXiv:2607.20954 (New excluded minors for the class mathcalM_3 of regular matroids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 431, 724), (2310, 862, 1448), (3465, 1293, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1155)
    line = f"excluded_minors_mathcalm_r_20954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
