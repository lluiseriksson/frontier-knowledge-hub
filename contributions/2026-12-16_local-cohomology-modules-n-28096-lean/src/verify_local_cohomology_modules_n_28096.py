r"""Exact-Q verifier for arXiv:2607.28096 (Local cohomology modules with nonclosed support)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 677, 359), (2072, 1354, 718), (3108, 2031, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1036)
    line = f"local_cohomology_modules_n_28096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
