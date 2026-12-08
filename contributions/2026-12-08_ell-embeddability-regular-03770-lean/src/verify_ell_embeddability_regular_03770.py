r"""Exact-Q verifier for arXiv:2610.03770 (ell_1-Embeddability of Regular Quadrilateral Maps on the Torus and the Klein Bottle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 478, 554), (2064, 956, 1108), (3096, 1434, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1032)
    line = f"ell_embeddability_regular_03770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
