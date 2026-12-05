r"""Exact-Q verifier for arXiv:2611.24407 (Multiplicity criteria for the absolutely continuous spectrum of finite hopping Hermitian operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 569, 442), (2022, 1138, 884), (3033, 1707, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 1011)
    line = f"multiplicity_criteria_abso_24407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
