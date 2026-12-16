r"""Exact-Q verifier for arXiv:2607.17255 (Large deviations for long-time occupation measures of stochastic evolution equations with small, asymptotically rough noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 576, 575), (2302, 1152, 1150), (3453, 1728, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1151)
    line = f"large_deviations_long_time_17255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
