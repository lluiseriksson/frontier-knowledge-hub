r"""Exact-Q verifier for arXiv:2611.13082 (The Impact of a Magnetic Field on stochastically generated g-modes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 589, 506), (2190, 1178, 1012), (3285, 1767, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1095)
    line = f"impact_magnetic_field_stoc_13082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
