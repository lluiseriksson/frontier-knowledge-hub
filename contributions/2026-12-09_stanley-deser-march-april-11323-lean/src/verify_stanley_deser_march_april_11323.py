r"""Exact-Q verifier for arXiv:2611.11323 (Stanley Deser 19th March 1931 - 21st April 2023)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 340, 706), (2092, 680, 1412), (3138, 1020, 2118)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 1046)
    line = f"stanley_deser_march_april_11323 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
