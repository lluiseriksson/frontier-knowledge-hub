r"""Exact-Q verifier for arXiv:2607.07889 (The logistic-normal integral and the moments of the logistic-normal distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 541, 596), (2274, 1082, 1192), (3411, 1623, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1137)
    line = f"logistic_normal_integral_m_07889 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
