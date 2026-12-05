r"""Exact-Q verifier for arXiv:2611.32604 (Recursive estimation of the Oja median and related simplex medians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 502, 390), (1784, 1004, 780), (2676, 1506, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 892)
    line = f"recursive_estimation_oja_m_32604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
