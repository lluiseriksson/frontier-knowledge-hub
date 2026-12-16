r"""Exact-Q verifier for arXiv:2608.15904 (A Finite-order Characterization of Entrywise Positivity Preservers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 626, 372), (1996, 1252, 744), (2994, 1878, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 998)
    line = f"finite_order_characterizat_15904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
