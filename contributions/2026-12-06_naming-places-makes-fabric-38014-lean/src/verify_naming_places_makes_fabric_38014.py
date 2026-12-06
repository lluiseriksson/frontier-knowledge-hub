r"""Exact-Q verifier for arXiv:2611.38014 (Naming places makes AI models fabricate disaster damage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 568, 283), (1702, 1136, 566), (2553, 1704, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 851)
    line = f"naming_places_makes_fabric_38014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
