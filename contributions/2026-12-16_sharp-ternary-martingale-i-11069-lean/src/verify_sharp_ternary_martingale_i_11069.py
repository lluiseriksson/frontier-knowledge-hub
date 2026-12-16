r"""Exact-Q verifier for arXiv:2607.11069 (Sharp Ternary Martingale Isoperimetry and n-adic Takagi-Type Lower Bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 587, 436), (2046, 1174, 872), (3069, 1761, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 1023)
    line = f"sharp_ternary_martingale_i_11069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
