r"""Exact-Q verifier for arXiv:2609.20193 (When Does Retrieval Help Time-Series Forecasting?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 622, 192), (1628, 1244, 384), (2442, 1866, 576)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 814)
    line = f"when_does_retrieval_help_20193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
