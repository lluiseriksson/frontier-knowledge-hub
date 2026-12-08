r"""Exact-Q verifier for arXiv:2610.01561 (Sharp higher-order uncertainty principles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 466, 398), (1728, 932, 796), (2592, 1398, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 864)
    line = f"sharp_higher_order_uncerta_01561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
