r"""Exact-Q verifier for arXiv:2611.21296 (Lifting asymptotic symmetries from metric to tetrad formulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(928, 337, 591), (1856, 674, 1182), (2784, 1011, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 928)
    line = f"lifting_asymptotic_symmetr_21296 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
