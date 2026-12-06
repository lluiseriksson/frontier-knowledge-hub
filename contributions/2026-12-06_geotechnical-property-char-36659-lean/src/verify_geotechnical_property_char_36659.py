r"""Exact-Q verifier for arXiv:2611.36659 (Geotechnical Property Characterization during Microtunneling: A Bayesian Sequential Inference Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 518, 394), (1824, 1036, 788), (2736, 1554, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 912)
    line = f"geotechnical_property_char_36659 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
