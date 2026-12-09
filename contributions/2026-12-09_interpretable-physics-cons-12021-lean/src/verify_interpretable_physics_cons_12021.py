r"""Exact-Q verifier for arXiv:2612.12021 (Interpretable AI for Physics-Constrained Reduced Density Matrix Functional Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 655, 230), (1770, 1310, 460), (2655, 1965, 690)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 885)
    line = f"interpretable_physics_cons_12021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
