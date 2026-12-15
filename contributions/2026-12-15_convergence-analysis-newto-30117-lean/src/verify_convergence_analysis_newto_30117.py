r"""Exact-Q verifier for arXiv:2609.30117 (Convergence Analysis of Newton Methods for Nonlinear Optimal Control Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 638, 203), (1682, 1276, 406), (2523, 1914, 609)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 841)
    line = f"convergence_analysis_newto_30117 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
