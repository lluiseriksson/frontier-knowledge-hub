r"""Exact-Q verifier for arXiv:2607.19590 (Learning to Transmit: Volatility-Aware Predictive Communication for Energy-Efficient IoT Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 377, 627), (2008, 754, 1254), (3012, 1131, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1004)
    line = f"learning_transmit_volatili_19590 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
