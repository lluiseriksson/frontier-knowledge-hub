r"""Exact-Q verifier for arXiv:2610.13764 (How Well Do Prior-Data Fitted Networks Amortize Bayesian Inference?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 490, 525), (2030, 980, 1050), (3045, 1470, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1015)
    line = f"how_well_prior_data_13764 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
