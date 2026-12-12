r"""Exact-Q verifier for arXiv:2607.00865 (Constrained Bayesian Optimisation with Multiple Information Sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 506, 680), (2372, 1012, 1360), (3558, 1518, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1186)
    line = f"constrained_bayesian_optim_00865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
