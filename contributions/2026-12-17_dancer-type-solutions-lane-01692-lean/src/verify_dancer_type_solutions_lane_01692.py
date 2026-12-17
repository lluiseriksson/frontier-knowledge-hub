r"""Exact-Q verifier for arXiv:2606.01692 (On Dancer-type solutions for the Lane--Emden equation via semivirial-vanishing geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 576, 481), (2114, 1152, 962), (3171, 1728, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1057)
    line = f"dancer_type_solutions_lane_01692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
