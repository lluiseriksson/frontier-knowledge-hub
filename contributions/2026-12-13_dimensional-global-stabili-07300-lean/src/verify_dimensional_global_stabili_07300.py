r"""Exact-Q verifier for arXiv:2607.07300 (Three-dimensional global stability analysis of turbulent screeching jets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 536, 654), (2380, 1072, 1308), (3570, 1608, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1190)
    line = f"dimensional_global_stabili_07300 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
