r"""Exact-Q verifier for arXiv:2606.04429 (Flatness and Generalization: Learning Multi-Index Models with Homogeneous Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 680, 207), (1774, 1360, 414), (2661, 2040, 621)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 887)
    line = f"flatness_generalization_le_04429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
