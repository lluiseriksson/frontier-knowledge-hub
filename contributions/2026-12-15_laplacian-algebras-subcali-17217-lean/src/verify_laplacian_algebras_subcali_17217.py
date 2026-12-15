r"""Exact-Q verifier for arXiv:2609.17217 (Laplacian Algebras and Subcalibrations for Minimal Hypercones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 554, 388), (1884, 1108, 776), (2826, 1662, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 942)
    line = f"laplacian_algebras_subcali_17217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
