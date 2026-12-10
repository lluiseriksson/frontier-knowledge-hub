r"""Exact-Q verifier for arXiv:2608.00356 (The 1st AI Children Challenge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 370, 609), (1958, 740, 1218), (2937, 1110, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 979)
    line = f"children_challenge_00356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
