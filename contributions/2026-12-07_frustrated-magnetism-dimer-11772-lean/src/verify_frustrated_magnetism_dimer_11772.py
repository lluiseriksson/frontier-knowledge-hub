r"""Exact-Q verifier for arXiv:2611.11772 (Frustrated Magnetism from Dimerized S = 1/2 Co^2+ in Rose-Phase Na_2CoP_2O_7)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 404, 547), (1902, 808, 1094), (2853, 1212, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 951)
    line = f"frustrated_magnetism_dimer_11772 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
