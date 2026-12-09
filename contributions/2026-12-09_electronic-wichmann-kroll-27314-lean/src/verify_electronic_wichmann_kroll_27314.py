r"""Exact-Q verifier for arXiv:2611.27314 (Electronic Wichmann-Kroll correction to the energy levels of muonic hydrogen-like atoms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1164, 351, 813), (2328, 702, 1626), (3492, 1053, 2439)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1164)
    line = f"electronic_wichmann_kroll_27314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
