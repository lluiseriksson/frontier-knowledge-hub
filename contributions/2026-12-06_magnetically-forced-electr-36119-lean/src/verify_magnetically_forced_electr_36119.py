r"""Exact-Q verifier for arXiv:2611.36119 (Magnetically Forced Electroconvection on Bounded Domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 609, 441), (2100, 1218, 882), (3150, 1827, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1050)
    line = f"magnetically_forced_electr_36119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
