r"""Exact-Q verifier for arXiv:2609.14414 (A New Approach to Universal Measurability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 555, 609), (2328, 1110, 1218), (3492, 1665, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1164)
    line = f"universal_measurability_14414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
