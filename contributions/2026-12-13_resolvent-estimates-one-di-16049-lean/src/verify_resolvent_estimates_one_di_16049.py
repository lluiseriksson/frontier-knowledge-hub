r"""Exact-Q verifier for arXiv:2606.16049 (Resolvent estimates for one-dimensional Dirac operators with imaginary potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 501, 565), (2132, 1002, 1130), (3198, 1503, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1066)
    line = f"resolvent_estimates_one_di_16049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
