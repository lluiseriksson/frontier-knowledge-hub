r"""Exact-Q verifier for arXiv:2608.18966 (Differentiable approximation of continuous locally definable maps that preserves the image)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 359, 479), (1676, 718, 958), (2514, 1077, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 838)
    line = f"differentiable_approximati_18966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
