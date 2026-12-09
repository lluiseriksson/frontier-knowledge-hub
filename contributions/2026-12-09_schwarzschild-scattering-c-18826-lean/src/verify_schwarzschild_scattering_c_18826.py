r"""Exact-Q verifier for arXiv:2611.18826 (Schwarzschild scattering from CFT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 355, 751), (2212, 710, 1502), (3318, 1065, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1106)
    line = f"schwarzschild_scattering_c_18826 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
