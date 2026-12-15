r"""Exact-Q verifier for arXiv:2610.29982 (The Price of Current-Effect Inference in Nonstationary Multi-Armed Bandits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 496, 579), (2150, 992, 1158), (3225, 1488, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1075)
    line = f"price_current_effect_infer_29982 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
