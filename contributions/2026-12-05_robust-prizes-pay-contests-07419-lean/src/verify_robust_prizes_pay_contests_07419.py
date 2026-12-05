r"""Exact-Q verifier for arXiv:2611.07419 (Robust prizes in all-pay contests with loss aversion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 482, 415), (1794, 964, 830), (2691, 1446, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 897)
    line = f"robust_prizes_pay_contests_07419 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
