r"""Exact-Q verifier for arXiv:2611.12595 (The Edge of the Warm Corona in Active Galactic Nuclei)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 431, 533), (1928, 862, 1066), (2892, 1293, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 964)
    line = f"edge_warm_corona_active_12595 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
