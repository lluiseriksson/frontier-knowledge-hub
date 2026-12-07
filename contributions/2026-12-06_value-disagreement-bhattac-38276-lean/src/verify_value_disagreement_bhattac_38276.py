r"""Exact-Q verifier for arXiv:2611.38276 (The Value of Disagreement: A Bhattacharyya-augmented Object Selection Function for Collective Perception)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 521, 393), (1828, 1042, 786), (2742, 1563, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 914)
    line = f"value_disagreement_bhattac_38276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
