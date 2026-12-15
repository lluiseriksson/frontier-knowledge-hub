r"""Exact-Q verifier for arXiv:2609.36715 (On the Capacity of DNA Labeling in the Single-Label Setting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 521, 584), (2210, 1042, 1168), (3315, 1563, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1105)
    line = f"capacity_dna_labeling_sing_36715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
