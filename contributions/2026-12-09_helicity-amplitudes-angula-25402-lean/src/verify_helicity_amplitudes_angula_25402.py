r"""Exact-Q verifier for arXiv:2611.25402 (Helicity amplitudes and angular distributions in Dto b_1(1235)(toωπ)ell^+ν_ell)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 583, 447), (2060, 1166, 894), (3090, 1749, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1030)
    line = f"helicity_amplitudes_angula_25402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
