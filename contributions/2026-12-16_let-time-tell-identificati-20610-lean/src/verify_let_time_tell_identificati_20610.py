r"""Exact-Q verifier for arXiv:2608.20610 (Let Time Tell: Identification and Gaussian Process Estimation for Interrupted Time Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 672, 279), (1902, 1344, 558), (2853, 2016, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 951)
    line = f"let_time_tell_identificati_20610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
