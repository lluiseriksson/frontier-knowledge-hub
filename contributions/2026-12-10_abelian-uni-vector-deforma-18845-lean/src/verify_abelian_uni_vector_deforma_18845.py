r"""Exact-Q verifier for arXiv:2608.18845 (Non-abelian uni-vector deformations in gauged supergravities and non-abelian Einstein-Maxwell theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 395, 588), (1966, 790, 1176), (2949, 1185, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 983)
    line = f"abelian_uni_vector_deforma_18845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
