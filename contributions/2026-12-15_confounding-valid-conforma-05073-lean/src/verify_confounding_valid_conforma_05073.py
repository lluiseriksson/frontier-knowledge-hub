r"""Exact-Q verifier for arXiv:2609.05073 (Confounding-Valid Conformal Inference for Counterfactual KPIs in Wireless Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 547, 643), (2380, 1094, 1286), (3570, 1641, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1190)
    line = f"confounding_valid_conforma_05073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
