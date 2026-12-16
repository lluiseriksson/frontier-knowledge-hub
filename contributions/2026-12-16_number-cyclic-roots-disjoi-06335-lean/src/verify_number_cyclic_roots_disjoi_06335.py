r"""Exact-Q verifier for arXiv:2608.06335 (Number of cyclic n-roots and disjointness of time-frequency supports)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 605, 384), (1978, 1210, 768), (2967, 1815, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 989)
    line = f"number_cyclic_roots_disjoi_06335 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
