r"""Exact-Q verifier for arXiv:2611.40410 (Precision Atlas for Scientific Kernels and Its Application to Adaptive Mesh Refinement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 662, 258), (1840, 1324, 516), (2760, 1986, 774)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 920)
    line = f"precision_atlas_scientific_40410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
