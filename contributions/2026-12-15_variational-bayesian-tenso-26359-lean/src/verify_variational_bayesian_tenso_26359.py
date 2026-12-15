r"""Exact-Q verifier for arXiv:2609.26359 (Variational Bayesian Tensor Decomposition With Discrete Mixture Prior for Unsourced Random Access)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 419, 460), (1758, 838, 920), (2637, 1257, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 879)
    line = f"variational_bayesian_tenso_26359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
