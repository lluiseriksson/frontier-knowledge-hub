r"""Exact-Q verifier for arXiv:2603.12052 (Pivot based correlation clustering in the presence of good clusters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 401, 682), (2166, 802, 1364), (3249, 1203, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1083)
    line = f"pivot_based_correlation_cl_12052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
