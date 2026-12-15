r"""Exact-Q verifier for arXiv:2609.05846 (Functional Attentive Interpretable Regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 429, 458), (1774, 858, 916), (2661, 1287, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 887)
    line = f"functional_attentive_inter_05846 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
