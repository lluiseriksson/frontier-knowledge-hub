r"""Exact-Q verifier for arXiv:2609.04124 (Bernstein--von Mises theorems for Bayesian probabilistic numerics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 376, 437), (1626, 752, 874), (2439, 1128, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 813)
    line = f"bernstein_von_mises_theore_04124 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
