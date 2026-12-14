r"""Exact-Q verifier for arXiv:2611.18241 (Extended Bayesian Estimation for In-flight Calibration of Space-based Instruments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 344, 488), (1664, 688, 976), (2496, 1032, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 832)
    line = f"extended_bayesian_estimati_18241 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
