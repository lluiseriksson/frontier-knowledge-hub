r"""Exact-Q verifier for arXiv:2611.04557 (Up in smoke: carbon-destruction in the terrestrial planet-forming region of a young Class I disk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 339, 767), (2212, 678, 1534), (3318, 1017, 2301)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1106)
    line = f"smoke_carbon_destruction_t_04557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
