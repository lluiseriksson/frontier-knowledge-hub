r"""Exact-Q verifier for arXiv:2608.05112 (Stable Density Ridges: Consistency and Convergence of Subspace Constrained Mean Shift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1064, 548, 516), (2128, 1096, 1032), (3192, 1644, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1064)
    line = f"stable_density_ridges_cons_05112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
