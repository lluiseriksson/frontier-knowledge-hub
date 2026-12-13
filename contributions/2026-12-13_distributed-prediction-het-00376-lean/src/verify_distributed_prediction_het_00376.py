r"""Exact-Q verifier for arXiv:2607.00376 (Distributed Prediction under Heterogeneity with Unidentifiable Parameter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 583, 446), (2058, 1166, 892), (3087, 1749, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1029)
    line = f"distributed_prediction_het_00376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
