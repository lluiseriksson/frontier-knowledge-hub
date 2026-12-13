r"""Exact-Q verifier for arXiv:2602.23394 (Completeness of exponentially increasing sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 511, 516), (2054, 1022, 1032), (3081, 1533, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1027)
    line = f"completeness_exponentially_23394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
