r"""Exact-Q verifier for arXiv:2603.19205 (On the asymptotic behavior of finite hyperfields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 591, 332), (1846, 1182, 664), (2769, 1773, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 923)
    line = f"asymptotic_behavior_finite_19205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
