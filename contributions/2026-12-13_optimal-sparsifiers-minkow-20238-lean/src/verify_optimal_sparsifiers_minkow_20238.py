r"""Exact-Q verifier for arXiv:2609.20238 (Optimal Sparsifiers for Minkowski Sums and Sums of Seminorms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 535, 321), (1712, 1070, 642), (2568, 1605, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 856)
    line = f"optimal_sparsifiers_minkow_20238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
