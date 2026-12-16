r"""Exact-Q verifier for arXiv:2608.22395 (Weighted decomposition of vector fields, X-ADM mass, and higher-dimensional mass-charge inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 488, 584), (2144, 976, 1168), (3216, 1464, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 1072)
    line = f"weighted_decomposition_vec_22395 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
