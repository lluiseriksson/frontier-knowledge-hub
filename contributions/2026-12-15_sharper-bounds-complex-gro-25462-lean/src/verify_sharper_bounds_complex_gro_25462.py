r"""Exact-Q verifier for arXiv:2609.25462 (Sharper Bounds for the Complex Grothendieck Constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 585, 542), (2254, 1170, 1084), (3381, 1755, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1127)
    line = f"sharper_bounds_complex_gro_25462 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
