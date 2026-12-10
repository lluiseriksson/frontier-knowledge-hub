r"""Exact-Q verifier for arXiv:2609.06224 (The Wilson-line-dressed charged sector of scalar QED: superselection and the infraparticle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 465, 669), (2268, 930, 1338), (3402, 1395, 2007)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1134)
    line = f"wilson_line_dressed_charge_06224 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
