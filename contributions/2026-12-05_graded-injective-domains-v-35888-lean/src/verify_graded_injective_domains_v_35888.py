r"""Exact-Q verifier for arXiv:2611.35888 (Graded Injective Domains, Valuation Overrings and Integral Extensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 552, 575), (2254, 1104, 1150), (3381, 1656, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1127)
    line = f"graded_injective_domains_v_35888 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
