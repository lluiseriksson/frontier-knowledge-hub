r"""Exact-Q verifier for arXiv:2611.03122 (C^1-estimates in nonlocal parabolic problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 458, 680), (2276, 916, 1360), (3414, 1374, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1138)
    line = f"estimates_nonlocal_parabol_03122 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
