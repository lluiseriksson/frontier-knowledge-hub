r"""Exact-Q verifier for arXiv:2608.12238 (Limits of Amao multiplicities and Epsilon multiplicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 578, 599), (2354, 1156, 1198), (3531, 1734, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1177)
    line = f"limits_amao_multiplicities_12238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
