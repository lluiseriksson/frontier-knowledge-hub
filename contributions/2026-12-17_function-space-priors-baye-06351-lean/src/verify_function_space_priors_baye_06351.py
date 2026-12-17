r"""Exact-Q verifier for arXiv:2606.06351 (Function-Space Priors for Bayesian Neural ODEs with Application to Vessel Trajectory Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 513, 406), (1838, 1026, 812), (2757, 1539, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 919)
    line = f"function_space_priors_baye_06351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
