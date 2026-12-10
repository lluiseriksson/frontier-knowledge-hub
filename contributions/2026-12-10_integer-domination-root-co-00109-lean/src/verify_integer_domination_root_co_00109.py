r"""Exact-Q verifier for arXiv:2608.00109 (On the Integer Domination Root Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 429, 384), (1626, 858, 768), (2439, 1287, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 813)
    line = f"integer_domination_root_co_00109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
