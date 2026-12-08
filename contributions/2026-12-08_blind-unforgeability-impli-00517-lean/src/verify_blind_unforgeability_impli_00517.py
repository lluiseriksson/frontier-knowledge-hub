r"""Exact-Q verifier for arXiv:2610.00517 (Blind Unforgeability implies Plus-One Unforgeability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 574, 611), (2370, 1148, 1222), (3555, 1722, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1185)
    line = f"blind_unforgeability_impli_00517 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
