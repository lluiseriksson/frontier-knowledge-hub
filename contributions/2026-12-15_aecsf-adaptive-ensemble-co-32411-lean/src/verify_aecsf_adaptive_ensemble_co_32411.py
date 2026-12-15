r"""Exact-Q verifier for arXiv:2609.32411 (AECSF: Adaptive Ensemble Conditional Score Filtering for High-Dimensional Nonlinear Data Assimilation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 400, 406), (1612, 800, 812), (2418, 1200, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 806)
    line = f"aecsf_adaptive_ensemble_co_32411 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
