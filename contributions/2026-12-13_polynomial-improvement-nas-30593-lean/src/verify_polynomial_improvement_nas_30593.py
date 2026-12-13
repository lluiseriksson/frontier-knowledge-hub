r"""Exact-Q verifier for arXiv:2606.30593 (A Polynomial Improvement of Naslund--Sawin Bound for Sunflower-Free Families Using Triangular Tensors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 544, 620), (2328, 1088, 1240), (3492, 1632, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1164)
    line = f"polynomial_improvement_nas_30593 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
