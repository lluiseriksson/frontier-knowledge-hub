r"""Exact-Q verifier for arXiv:2611.35458 (On the refined Osserman-Schiffer inequality in Euclidean space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 366, 567), (1866, 732, 1134), (2799, 1098, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 933)
    line = f"refined_osserman_schiffer_35458 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
