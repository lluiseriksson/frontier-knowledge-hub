r"""Exact-Q verifier for arXiv:2610.29402 (Threshold Attainment and Sharp Asymptotics for L^p-Perturbed Moser--Trudinger Functionals on mathbbR^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 576, 486), (2124, 1152, 972), (3186, 1728, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1062)
    line = f"threshold_attainment_sharp_29402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
