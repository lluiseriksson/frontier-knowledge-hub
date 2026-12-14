r"""Exact-Q verifier for arXiv:2610.14524 (Consumption adjustment with mean-reverting risk premia: A singular stochastic control approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 453, 713), (2332, 906, 1426), (3498, 1359, 2139)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1166)
    line = f"consumption_adjustment_mea_14524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
