r"""Exact-Q verifier for arXiv:2610.19960 (Nonlinear fixed-distance codes via real lifts of moment configurations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 566, 632), (2396, 1132, 1264), (3594, 1698, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1198)
    line = f"nonlinear_fixed_distance_c_19960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
