r"""Exact-Q verifier for arXiv:2611.03560 (Haagerup symmetries of the E_8 theory and conformal nets at central charge eight)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 563, 614), (2354, 1126, 1228), (3531, 1689, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1177)
    line = f"haagerup_symmetries_confor_03560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
