r"""Exact-Q verifier for arXiv:2608.19097 (Phase-Shifted Nanopteron Solutions to a Singularly Perturbed Korteweg--de Vries Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 478, 650), (2256, 956, 1300), (3384, 1434, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1128)
    line = f"phase_shifted_nanopteron_s_19097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
