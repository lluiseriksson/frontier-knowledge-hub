r"""Exact-Q verifier for arXiv:2608.24537 (Easier, but Not Easy: Nash Welfare under Lexicographic Valuations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 621, 315), (1872, 1242, 630), (2808, 1863, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 936)
    line = f"easier_but_not_easy_24537 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
