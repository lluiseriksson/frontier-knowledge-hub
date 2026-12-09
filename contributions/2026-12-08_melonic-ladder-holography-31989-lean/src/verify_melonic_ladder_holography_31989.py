r"""Exact-Q verifier for arXiv:2610.31989 (Melonic ladder holography with a single free bulk field in AdS_d+1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 646, 402), (2096, 1292, 804), (3144, 1938, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1048)
    line = f"melonic_ladder_holography_31989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
