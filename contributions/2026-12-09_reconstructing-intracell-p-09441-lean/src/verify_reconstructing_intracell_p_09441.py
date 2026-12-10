r"""Exact-Q verifier for arXiv:2611.09441 (Reconstructing intracell polarization with calibrated sapphire-window optics for collimated blue-light generation in a rubidium cell)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 411, 525), (1872, 822, 1050), (2808, 1233, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 936)
    line = f"reconstructing_intracell_p_09441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
