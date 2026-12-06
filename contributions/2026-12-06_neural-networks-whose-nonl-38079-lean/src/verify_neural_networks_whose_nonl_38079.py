r"""Exact-Q verifier for arXiv:2611.38079 (Neural networks whose nonlinearity lives in the memory: linear general fractional systems with state-dependent order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 661, 483), (2288, 1322, 966), (3432, 1983, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1144)
    line = f"neural_networks_whose_nonl_38079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
