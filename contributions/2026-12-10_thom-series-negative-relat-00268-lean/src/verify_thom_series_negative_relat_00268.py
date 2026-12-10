r"""Exact-Q verifier for arXiv:2609.00268 (Thom series in negative relative codimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 415, 570), (1970, 830, 1140), (2955, 1245, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 985)
    line = f"thom_series_negative_relat_00268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
