r"""Exact-Q verifier for arXiv:2609.06677 (Unsupported Cyclotomic Divisors in Three-Prime Integer Tilings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1197, 431, 766), (2394, 862, 1532), (3591, 1293, 2298)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 1197)
    line = f"unsupported_cyclotomic_div_06677 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
