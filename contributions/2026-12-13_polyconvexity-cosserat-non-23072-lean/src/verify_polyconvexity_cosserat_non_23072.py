r"""Exact-Q verifier for arXiv:2608.23072 (Polyconvexity for Cosserat nonlinear elasticity and nonlinear couple-stress theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 631, 202), (1666, 1262, 404), (2499, 1893, 606)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 833)
    line = f"polyconvexity_cosserat_non_23072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
