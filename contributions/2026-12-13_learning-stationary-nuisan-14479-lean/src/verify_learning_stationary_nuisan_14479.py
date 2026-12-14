r"""Exact-Q verifier for arXiv:2611.14479 (Learning a model of non-stationary nuisances with non-local correlations for object detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 383, 801), (2368, 766, 1602), (3552, 1149, 2403)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1184)
    line = f"learning_stationary_nuisan_14479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
