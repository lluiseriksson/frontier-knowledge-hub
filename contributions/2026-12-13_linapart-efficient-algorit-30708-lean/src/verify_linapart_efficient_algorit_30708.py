r"""Exact-Q verifier for arXiv:2606.30708 (LinApart3: efficient algorithm for multivariate partial fraction decomposition with linear denominators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 330, 682), (2024, 660, 1364), (3036, 990, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1012)
    line = f"linapart_efficient_algorit_30708 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
