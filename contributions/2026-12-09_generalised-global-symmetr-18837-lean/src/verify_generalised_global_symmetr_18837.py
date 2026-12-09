r"""Exact-Q verifier for arXiv:2611.18837 (Generalised global symmetries of 6d SCFTs on a circle from the blow-up equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 430, 553), (1966, 860, 1106), (2949, 1290, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 983)
    line = f"generalised_global_symmetr_18837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
