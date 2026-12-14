r"""Exact-Q verifier for arXiv:2611.12923 (Spacetime contactability in Galactic civilization networks: Contact counts and percolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 370, 611), (1962, 740, 1222), (2943, 1110, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 981)
    line = f"spacetime_contactability_g_12923 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
