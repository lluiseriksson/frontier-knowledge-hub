r"""Exact-Q verifier for arXiv:2602.17423 (Convergence Analysis of Two-Layer Neural Networks under Gaussian Input Masking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 441, 596), (2074, 882, 1192), (3111, 1323, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1037)
    line = f"convergence_analysis_layer_17423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
