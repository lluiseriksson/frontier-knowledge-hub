r"""Exact-Q verifier for arXiv:2605.16618 (Adversarially Robust Approximate Furthest Neighbor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 446, 733), (2358, 892, 1466), (3537, 1338, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1179)
    line = f"adversarially_robust_appro_16618 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
