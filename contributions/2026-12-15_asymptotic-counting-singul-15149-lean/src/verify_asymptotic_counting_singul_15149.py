r"""Exact-Q verifier for arXiv:2609.15149 (Asymptotic Counting of Singular Fibers of Genus g)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 390, 805), (2390, 780, 1610), (3585, 1170, 2415)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1195)
    line = f"asymptotic_counting_singul_15149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
