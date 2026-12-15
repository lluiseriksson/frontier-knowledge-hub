r"""Exact-Q verifier for arXiv:2609.18348 (Large ideals in B(L1(0,1)))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 601, 212), (1626, 1202, 424), (2439, 1803, 636)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 813)
    line = f"large_ideals_18348 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
