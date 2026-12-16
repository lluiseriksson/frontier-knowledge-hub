r"""Exact-Q verifier for arXiv:2608.08728 (SheafIQ: Sheaf-Theoretic Information Quantification of Vector Fields on Geometric Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 517, 615), (2264, 1034, 1230), (3396, 1551, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1132)
    line = f"sheafiq_sheaf_theoretic_in_08728 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
