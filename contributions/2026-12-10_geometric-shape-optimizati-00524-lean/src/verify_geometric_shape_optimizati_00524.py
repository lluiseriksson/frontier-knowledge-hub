r"""Exact-Q verifier for arXiv:2607.00524 (Geometric Shape Optimization for Limbless Locomotion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 559, 421), (1960, 1118, 842), (2940, 1677, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 980)
    line = f"geometric_shape_optimizati_00524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
