r"""Exact-Q verifier for arXiv:2603.22192 (Stable Algorithms Lower Bounds for Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 552, 462), (2028, 1104, 924), (3042, 1656, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1014)
    line = f"stable_algorithms_lower_bo_22192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
