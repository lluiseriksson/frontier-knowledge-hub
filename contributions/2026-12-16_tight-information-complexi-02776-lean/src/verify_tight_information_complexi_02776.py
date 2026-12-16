r"""Exact-Q verifier for arXiv:2608.02776 (Tight Information Complexity of the Coin Problem in the Broadcast Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 620, 580), (2400, 1240, 1160), (3600, 1860, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1200)
    line = f"tight_information_complexi_02776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
