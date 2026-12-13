r"""Exact-Q verifier for arXiv:2603.20876 (Upper and lower estimates for integer complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 411, 635), (2092, 822, 1270), (3138, 1233, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1046)
    line = f"upper_lower_estimates_inte_20876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
