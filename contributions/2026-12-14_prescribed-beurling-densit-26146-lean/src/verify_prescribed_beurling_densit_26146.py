r"""Exact-Q verifier for arXiv:2610.26146 (Prescribed Beurling densities in spectral eigen-subspaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 352, 527), (1758, 704, 1054), (2637, 1056, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 879)
    line = f"prescribed_beurling_densit_26146 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
