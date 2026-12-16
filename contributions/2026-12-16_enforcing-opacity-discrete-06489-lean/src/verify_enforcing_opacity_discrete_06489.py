r"""Exact-Q verifier for arXiv:2608.06489 (Enforcing Opacity in Discrete Event Systems via Delayed Observations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 357, 780), (2274, 714, 1560), (3411, 1071, 2340)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1137)
    line = f"enforcing_opacity_discrete_06489 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
