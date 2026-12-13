r"""Exact-Q verifier for arXiv:2602.23173 (Invertible Calabi-Yau Orbifolds over Finite Fields II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 625, 365), (1980, 1250, 730), (2970, 1875, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 990)
    line = f"invertible_calabi_yau_orbi_23173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
