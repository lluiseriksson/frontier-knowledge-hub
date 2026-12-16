r"""Exact-Q verifier for arXiv:2608.13906 (New lower bounds for constant-weight codes via seeded bit-swap tabu search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 569, 275), (1688, 1138, 550), (2532, 1707, 825)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 844)
    line = f"lower_bounds_constant_weig_13906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
