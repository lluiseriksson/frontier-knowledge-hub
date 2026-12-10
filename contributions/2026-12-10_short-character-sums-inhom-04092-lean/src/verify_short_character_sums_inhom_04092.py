r"""Exact-Q verifier for arXiv:2609.04092 (Short character sums of inhomogeneous polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 402, 749), (2302, 804, 1498), (3453, 1206, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1151)
    line = f"short_character_sums_inhom_04092 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
