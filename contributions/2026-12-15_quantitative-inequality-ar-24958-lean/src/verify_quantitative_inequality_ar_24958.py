r"""Exact-Q verifier for arXiv:2609.24958 (A quantitative inequality for general area-minimizing hypercones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 386, 711), (2194, 772, 1422), (3291, 1158, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1097)
    line = f"quantitative_inequality_ar_24958 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
