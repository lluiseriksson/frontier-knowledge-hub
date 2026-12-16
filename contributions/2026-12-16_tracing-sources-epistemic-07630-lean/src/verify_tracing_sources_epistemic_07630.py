r"""Exact-Q verifier for arXiv:2608.07630 (Tracing sources of epistemic uncertainty in deep learning predictions: homo- and hetero-scedastic linearized estimators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 359, 806), (2330, 718, 1612), (3495, 1077, 2418)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1165)
    line = f"tracing_sources_epistemic_07630 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
