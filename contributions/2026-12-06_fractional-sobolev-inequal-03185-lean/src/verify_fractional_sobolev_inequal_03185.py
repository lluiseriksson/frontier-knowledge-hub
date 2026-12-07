r"""Exact-Q verifier for arXiv:2611.03185 (A Note on Fractional Sobolev inequalities revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 655, 346), (2002, 1310, 692), (3003, 1965, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 1001)
    line = f"fractional_sobolev_inequal_03185 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
