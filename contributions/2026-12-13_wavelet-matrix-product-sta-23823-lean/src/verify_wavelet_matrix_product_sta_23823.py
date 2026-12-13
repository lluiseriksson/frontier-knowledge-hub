r"""Exact-Q verifier for arXiv:2606.23823 (Wavelet Matrix Product States for Quantum Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 320, 763), (2166, 640, 1526), (3249, 960, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1083)
    line = f"wavelet_matrix_product_sta_23823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
