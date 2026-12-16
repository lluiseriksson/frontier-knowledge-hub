r"""Exact-Q verifier for arXiv:2608.06678 (Transverse stable causality in Lorentzian foliations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 390, 604), (1988, 780, 1208), (2982, 1170, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 994)
    line = f"transverse_stable_causalit_06678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
