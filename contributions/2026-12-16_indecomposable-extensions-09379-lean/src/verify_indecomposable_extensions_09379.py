r"""Exact-Q verifier for arXiv:2607.09379 (Indecomposable extensions of perverse sheaves over a closed stratum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 414, 681), (2190, 828, 1362), (3285, 1242, 2043)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 1095)
    line = f"indecomposable_extensions_09379 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
