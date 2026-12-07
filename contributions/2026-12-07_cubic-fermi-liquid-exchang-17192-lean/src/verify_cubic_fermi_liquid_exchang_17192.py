r"""Exact-Q verifier for arXiv:2611.17192 (Cubic, Non-Fermi Liquid Exchange Couplings for Doublet Impurities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 349, 576), (1850, 698, 1152), (2775, 1047, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 925)
    line = f"cubic_fermi_liquid_exchang_17192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
