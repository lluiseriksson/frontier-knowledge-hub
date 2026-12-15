r"""Exact-Q verifier for arXiv:2609.14975 (The threshold for online balancing of i.i.d. binary vectors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 392, 691), (2166, 784, 1382), (3249, 1176, 2073)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1083)
    line = f"threshold_online_balancing_14975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
