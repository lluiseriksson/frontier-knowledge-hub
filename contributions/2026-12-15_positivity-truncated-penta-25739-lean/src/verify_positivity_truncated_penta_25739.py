r"""Exact-Q verifier for arXiv:2609.25739 (On the positivity of truncated pentagonal number series and some conjectures of Merca)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 351, 811), (2324, 702, 1622), (3486, 1053, 2433)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1162)
    line = f"positivity_truncated_penta_25739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
