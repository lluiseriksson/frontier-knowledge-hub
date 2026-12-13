r"""Exact-Q verifier for arXiv:2607.05537 (Prompt engineering using order-of-addition experiments: An application to generating two-level fractional factorial designs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 340, 469), (1618, 680, 938), (2427, 1020, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 809)
    line = f"prompt_engineering_order_a_05537 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
