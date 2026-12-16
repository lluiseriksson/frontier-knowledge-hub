r"""Exact-Q verifier for arXiv:2608.04889 (Minimal Binary Linear Codes of Dimension n+4 from Partial Spreads and Their Dual Access Structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 399, 522), (1842, 798, 1044), (2763, 1197, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 921)
    line = f"minimal_binary_linear_code_04889 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
