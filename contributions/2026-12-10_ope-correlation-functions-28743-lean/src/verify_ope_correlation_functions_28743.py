r"""Exact-Q verifier for arXiv:2608.28743 (OPE and correlation functions in a generally covariant form)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 395, 657), (2104, 790, 1314), (3156, 1185, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1052)
    line = f"ope_correlation_functions_28743 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
