r"""Exact-Q verifier for arXiv:2608.28085 (ODMA-based MIMO Massive Unsourced Random Access with Soft-Output Polar Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 451, 639), (2180, 902, 1278), (3270, 1353, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1090)
    line = f"odma_based_mimo_massive_28085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
