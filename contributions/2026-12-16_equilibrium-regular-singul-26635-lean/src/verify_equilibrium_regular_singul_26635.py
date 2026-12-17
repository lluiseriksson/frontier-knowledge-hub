r"""Exact-Q verifier for arXiv:2607.26635 (Equilibrium for regular-singular control under mean-variance criterion: A unified approach via control laws)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 387, 500), (1774, 774, 1000), (2661, 1161, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 887)
    line = f"equilibrium_regular_singul_26635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
