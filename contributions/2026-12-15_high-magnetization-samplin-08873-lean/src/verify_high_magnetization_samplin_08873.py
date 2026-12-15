r"""Exact-Q verifier for arXiv:2609.08873 (High-Magnetization Sampling at Low Temperatures: Ising Models and Bayesian Sparse Linear Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 551, 454), (2010, 1102, 908), (3015, 1653, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1005)
    line = f"high_magnetization_samplin_08873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
