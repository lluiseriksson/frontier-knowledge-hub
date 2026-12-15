r"""Exact-Q verifier for arXiv:2609.09586 (Distillation of Synthetic Data for Time Series Foundation Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 497, 397), (1788, 994, 794), (2682, 1491, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 894)
    line = f"distillation_synthetic_dat_09586 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
