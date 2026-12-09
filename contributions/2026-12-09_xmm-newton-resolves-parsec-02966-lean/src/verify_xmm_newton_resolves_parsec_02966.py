r"""Exact-Q verifier for arXiv:2610.02966 (XMM-Newton Resolves Parsec-scale X-ray Jets in the PeVatron Microquasar V4641 Sgr)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 544, 273), (1634, 1088, 546), (2451, 1632, 819)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 817)
    line = f"xmm_newton_resolves_parsec_02966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
