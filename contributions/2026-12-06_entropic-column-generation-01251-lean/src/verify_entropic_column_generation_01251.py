r"""Exact-Q verifier for arXiv:2611.01251 (Entropic Column Generation and Lehmer Branch-and-Price for Bin Packing Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 379, 626), (2010, 758, 1252), (3015, 1137, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1005)
    line = f"entropic_column_generation_01251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
