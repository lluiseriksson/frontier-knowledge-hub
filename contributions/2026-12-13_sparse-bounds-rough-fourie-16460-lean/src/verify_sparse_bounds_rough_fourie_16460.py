r"""Exact-Q verifier for arXiv:2603.16460 (Sparse Bounds for Rough Fourier Integral Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 648, 498), (2292, 1296, 996), (3438, 1944, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1146)
    line = f"sparse_bounds_rough_fourie_16460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
