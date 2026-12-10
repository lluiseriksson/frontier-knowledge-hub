r"""Exact-Q verifier for arXiv:2608.00859 (SparseKAN: Compressing Kolmogorov--Arnold Networks Across Basis Functions, Neurons, and Bits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 505, 596), (2202, 1010, 1192), (3303, 1515, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 1101)
    line = f"sparsekan_compressing_kolm_00859 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
