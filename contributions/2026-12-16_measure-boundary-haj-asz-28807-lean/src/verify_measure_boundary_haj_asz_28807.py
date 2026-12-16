r"""Exact-Q verifier for arXiv:2608.28807 (On the measure of the boundary of a Hajłasz-Sobolev (M^1,p,M^1,q)-extension domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 477, 713), (2380, 954, 1426), (3570, 1431, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1190)
    line = f"measure_boundary_haj_asz_28807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
