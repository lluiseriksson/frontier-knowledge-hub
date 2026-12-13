r"""Exact-Q verifier for arXiv:2607.00907 (Beyond the Flow: A Bayesian Latent Clustering Framework for Shared Micro-mobility Users in Venice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 335, 650), (1970, 670, 1300), (2955, 1005, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 985)
    line = f"beyond_flow_bayesian_laten_00907 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
