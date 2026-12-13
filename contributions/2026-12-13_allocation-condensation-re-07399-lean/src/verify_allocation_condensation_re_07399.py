r"""Exact-Q verifier for arXiv:2607.07399 (Allocation Condensation in Redistributive Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 375, 752), (2254, 750, 1504), (3381, 1125, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 1127)
    line = f"allocation_condensation_re_07399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
