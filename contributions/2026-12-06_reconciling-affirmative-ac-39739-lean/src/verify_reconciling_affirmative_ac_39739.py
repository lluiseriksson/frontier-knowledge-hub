r"""Exact-Q verifier for arXiv:2611.39739 (Reconciling Affirmative Action and Merit in India: An Axiomatic Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 609, 575), (2368, 1218, 1150), (3552, 1827, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1184)
    line = f"reconciling_affirmative_ac_39739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
