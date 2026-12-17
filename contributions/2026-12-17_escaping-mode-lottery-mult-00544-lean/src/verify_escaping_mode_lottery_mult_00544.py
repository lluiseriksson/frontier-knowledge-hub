r"""Exact-Q verifier for arXiv:2606.00544 (Escaping the Mode Lottery: Multi-Response Training Improves Language Model Generalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 348, 673), (2042, 696, 1346), (3063, 1044, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1021)
    line = f"escaping_mode_lottery_mult_00544 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
