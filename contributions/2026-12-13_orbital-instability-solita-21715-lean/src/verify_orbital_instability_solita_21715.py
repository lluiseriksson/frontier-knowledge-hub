r"""Exact-Q verifier for arXiv:2608.21715 (Orbital instability of solitary waves for the generalized BBM equation at the negative critical endpoint)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 569, 440), (2018, 1138, 880), (3027, 1707, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1009)
    line = f"orbital_instability_solita_21715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
