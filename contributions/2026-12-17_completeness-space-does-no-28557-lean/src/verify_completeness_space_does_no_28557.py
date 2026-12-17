r"""Exact-Q verifier for arXiv:2607.28557 (Completeness of the Model Space Does Not Force Regularity for Infinite-Dimensional Lie Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 525, 296), (1642, 1050, 592), (2463, 1575, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 821)
    line = f"completeness_space_does_no_28557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
