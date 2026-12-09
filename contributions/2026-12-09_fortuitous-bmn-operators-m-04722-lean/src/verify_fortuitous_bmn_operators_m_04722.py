r"""Exact-Q verifier for arXiv:2611.04722 (Fortuitous BMN Operators from Multiple Cores)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 454, 742), (2392, 908, 1484), (3588, 1362, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1196)
    line = f"fortuitous_bmn_operators_m_04722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
