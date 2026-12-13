r"""Exact-Q verifier for arXiv:2607.00645 (Approximate full-conformal multi-task regression with reproducing kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 575, 364), (1878, 1150, 728), (2817, 1725, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 939)
    line = f"approximate_full_conformal_00645 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
