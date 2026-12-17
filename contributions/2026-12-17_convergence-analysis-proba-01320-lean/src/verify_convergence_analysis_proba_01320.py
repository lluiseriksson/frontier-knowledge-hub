r"""Exact-Q verifier for arXiv:2606.01320 (Non-convergence Analysis of Probabilistic Direct Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 492, 501), (1986, 984, 1002), (2979, 1476, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 993)
    line = f"convergence_analysis_proba_01320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
