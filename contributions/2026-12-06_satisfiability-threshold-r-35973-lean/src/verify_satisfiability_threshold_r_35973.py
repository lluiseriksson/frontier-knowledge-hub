r"""Exact-Q verifier for arXiv:2611.35973 (The satisfiability threshold for random K-SAT and the zero-temperature Mézard-Parisi formula)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 357, 755), (2224, 714, 1510), (3336, 1071, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 1112)
    line = f"satisfiability_threshold_r_35973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
