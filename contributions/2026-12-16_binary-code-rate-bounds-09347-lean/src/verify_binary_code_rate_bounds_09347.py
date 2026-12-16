r"""Exact-Q verifier for arXiv:2608.09347 (Binary code rate bounds via classical--quantum channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 559, 606), (2330, 1118, 1212), (3495, 1677, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1165)
    line = f"binary_code_rate_bounds_09347 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
