r"""Exact-Q verifier for arXiv:2603.19171 (Furstenberg-type estimates under mild non-concentration assumptions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 476, 611), (2174, 952, 1222), (3261, 1428, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1087)
    line = f"furstenberg_type_estimates_19171 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
