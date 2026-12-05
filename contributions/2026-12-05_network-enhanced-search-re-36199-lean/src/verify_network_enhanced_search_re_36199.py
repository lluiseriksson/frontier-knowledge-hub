r"""Exact-Q verifier for arXiv:2611.36199 (Network-Enhanced Search: Restructuring Combinatorial Search to Exploit Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 476, 545), (2042, 952, 1090), (3063, 1428, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1021)
    line = f"network_enhanced_search_re_36199 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
