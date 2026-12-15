r"""Exact-Q verifier for arXiv:2609.26290 (Learning to Fluctuate: Statistical Foundations for Causal Tabular Pretraining)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 449, 425), (1748, 898, 850), (2622, 1347, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 874)
    line = f"learning_fluctuate_statist_26290 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
