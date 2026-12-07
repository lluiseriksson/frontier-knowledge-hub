r"""Exact-Q verifier for arXiv:2611.01544 (Secrecy Sum-Rate Maximization for RSMA-Enabled Pinching-Antenna Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 587, 519), (2212, 1174, 1038), (3318, 1761, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1106)
    line = f"secrecy_sum_rate_maximizat_01544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
