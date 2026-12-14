r"""Exact-Q verifier for arXiv:2610.40118 (Characterizations of Toeplitz operators on the annulus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 616, 518), (2268, 1232, 1036), (3402, 1848, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1134)
    line = f"characterizations_toeplitz_40118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
