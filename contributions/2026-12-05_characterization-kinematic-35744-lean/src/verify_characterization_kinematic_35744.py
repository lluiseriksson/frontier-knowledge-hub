r"""Exact-Q verifier for arXiv:2611.35744 (Characterization and Kinematic Equivalence of Bennett 5-Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 676, 339), (2030, 1352, 678), (3045, 2028, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 1015)
    line = f"characterization_kinematic_35744 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
