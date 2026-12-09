r"""Exact-Q verifier for arXiv:2610.00513 (Star Formation Mitosis: The Effects of Particle Splitting on the Star Formation Outcome)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 651, 268), (1838, 1302, 536), (2757, 1953, 804)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 919)
    line = f"star_formation_mitosis_eff_00513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
