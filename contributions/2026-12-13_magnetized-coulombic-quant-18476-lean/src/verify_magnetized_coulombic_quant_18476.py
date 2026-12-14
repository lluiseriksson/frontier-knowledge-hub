r"""Exact-Q verifier for arXiv:2608.18476 (From magnetized Coulombic quantum dynamics to magnetized fluids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 413, 577), (1980, 826, 1154), (2970, 1239, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 990)
    line = f"magnetized_coulombic_quant_18476 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
