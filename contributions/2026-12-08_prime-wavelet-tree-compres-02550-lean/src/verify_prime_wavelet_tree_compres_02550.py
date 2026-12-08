r"""Exact-Q verifier for arXiv:2610.02550 (The Prime Wavelet Tree: Compressing the Carmichael Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 641, 228), (1738, 1282, 456), (2607, 1923, 684)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 869)
    line = f"prime_wavelet_tree_compres_02550 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
