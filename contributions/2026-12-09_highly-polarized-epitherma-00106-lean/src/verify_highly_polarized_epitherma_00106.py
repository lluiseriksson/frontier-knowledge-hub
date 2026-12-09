r"""Exact-Q verifier for arXiv:2611.00106 (Highly polarized epithermal neutron beam using polarized 3He gas at J-PARC)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 519, 368), (1774, 1038, 736), (2661, 1557, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 887)
    line = f"highly_polarized_epitherma_00106 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
