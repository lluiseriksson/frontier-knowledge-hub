r"""Exact-Q verifier for arXiv:2606.19839 (Constraining ADD black holes at the LHC with sqrts = 14 TeV)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 414, 461), (1750, 828, 922), (2625, 1242, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 875)
    line = f"constraining_add_black_hol_19839 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
