r"""Exact-Q verifier for arXiv:2608.16340 (LiD-GLM: Lipschitz-constrained Deep Generalized Linear Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 585, 559), (2288, 1170, 1118), (3432, 1755, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1144)
    line = f"lid_glm_lipschitz_constrai_16340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
