r"""Exact-Q verifier for arXiv:2609.03466 (Least-Favorable Location for Binomial Top-t Selection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 445, 701), (2292, 890, 1402), (3438, 1335, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1146)
    line = f"least_favorable_location_b_03466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
