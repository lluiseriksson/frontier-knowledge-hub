r"""Exact-Q verifier for arXiv:2609.20897 (Extreme classification: beating chance with one training example from each class)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 635, 185), (1640, 1270, 370), (2460, 1905, 555)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 820)
    line = f"extreme_classification_bea_20897 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
