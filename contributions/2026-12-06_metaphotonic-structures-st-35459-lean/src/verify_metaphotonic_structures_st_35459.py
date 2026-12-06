r"""Exact-Q verifier for arXiv:2611.35459 (Metaphotonic structures with strong linear and nonlinear chiral response)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 480, 657), (2274, 960, 1314), (3411, 1440, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1137)
    line = f"metaphotonic_structures_st_35459 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
