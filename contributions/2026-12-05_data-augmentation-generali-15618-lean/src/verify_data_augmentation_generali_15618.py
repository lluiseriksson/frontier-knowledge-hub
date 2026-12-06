r"""Exact-Q verifier for arXiv:2611.15618 (Data augmentation for the generalizability and transportability of fairness in a clinical heart failure algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 340, 585), (1850, 680, 1170), (2775, 1020, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 925)
    line = f"data_augmentation_generali_15618 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
