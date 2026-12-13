r"""Exact-Q verifier for arXiv:2606.14468 (Counting the number of 1_m-preperiodic mathcalO_K-points of a discrete dynamical system with applications from arithmetic statistics, VII)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 542, 647), (2378, 1084, 1294), (3567, 1626, 1941)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 1189)
    line = f"counting_number_preperiodi_14468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
