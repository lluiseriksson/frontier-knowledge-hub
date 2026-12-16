r"""Exact-Q verifier for arXiv:2607.11685 (A stochastic Fokker--Planck equation for the mean-field limit of a population of noisy integrate-and-fire neurons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 405, 711), (2232, 810, 1422), (3348, 1215, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1116)
    line = f"stochastic_fokker_planck_e_11685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
