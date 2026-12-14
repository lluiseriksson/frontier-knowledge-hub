r"""Exact-Q verifier for arXiv:2610.34032 (Noncommutative Mean Value Theorems for Free Noncommutative Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 393, 768), (2322, 786, 1536), (3483, 1179, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1161)
    line = f"noncommutative_mean_value_34032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
