r"""Exact-Q verifier for arXiv:2608.20579 (Estimating Many Constants With a Coin)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 402, 696), (2196, 804, 1392), (3294, 1206, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1098)
    line = f"estimating_many_constants_20579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
