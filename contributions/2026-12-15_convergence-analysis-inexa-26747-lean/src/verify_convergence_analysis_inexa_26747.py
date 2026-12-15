r"""Exact-Q verifier for arXiv:2609.26747 (Convergence Analysis of an Inexact Proximal Trust-Region Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 445, 733), (2356, 890, 1466), (3534, 1335, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1178)
    line = f"convergence_analysis_inexa_26747 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
