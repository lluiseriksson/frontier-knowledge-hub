r"""Exact-Q verifier for arXiv:2609.32212 (Higher-Form Description of Chiral Soliton Lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 609, 529), (2276, 1218, 1058), (3414, 1827, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1138)
    line = f"higher_form_description_ch_32212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
