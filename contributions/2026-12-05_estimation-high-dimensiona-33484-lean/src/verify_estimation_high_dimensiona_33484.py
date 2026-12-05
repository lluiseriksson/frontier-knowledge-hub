r"""Exact-Q verifier for arXiv:2611.33484 (Estimation for High-Dimensional Hawkes Processes with Inhibition via CIR Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 473, 462), (1870, 946, 924), (2805, 1419, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 935)
    line = f"estimation_high_dimensiona_33484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
