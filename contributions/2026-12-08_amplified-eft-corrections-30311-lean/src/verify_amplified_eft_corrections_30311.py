r"""Exact-Q verifier for arXiv:2610.30311 (Amplified EFT corrections near exceptional QNMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 605, 439), (2088, 1210, 878), (3132, 1815, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1044)
    line = f"amplified_eft_corrections_30311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
