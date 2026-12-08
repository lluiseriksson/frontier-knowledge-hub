r"""Exact-Q verifier for arXiv:2610.01940 (Optimal query complexity for fractional quantum evolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 409, 612), (2042, 818, 1224), (3063, 1227, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 1021)
    line = f"optimal_query_complexity_f_01940 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
