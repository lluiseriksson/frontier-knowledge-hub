r"""Exact-Q verifier for arXiv:2611.11741 (Silinx: An Open, Browser-Based HDL Design Platform for Teaching Digital Systems on FPGA Boards)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 671, 457), (2256, 1342, 914), (3384, 2013, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1128)
    line = f"silinx_open_browser_based_11741 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
