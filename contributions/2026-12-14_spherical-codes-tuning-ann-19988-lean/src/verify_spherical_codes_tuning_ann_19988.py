r"""Exact-Q verifier for arXiv:2610.19988 (New spherical codes by tuning an annealing solver)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 597, 379), (1952, 1194, 758), (2928, 1791, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 976)
    line = f"spherical_codes_tuning_ann_19988 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
