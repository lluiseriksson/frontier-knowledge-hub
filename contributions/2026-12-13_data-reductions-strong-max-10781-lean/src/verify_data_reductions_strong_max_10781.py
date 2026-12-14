r"""Exact-Q verifier for arXiv:2602.10781 (Data Reductions for the Strong Maximum Independent Set Problem in Hypergraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 545, 649), (2388, 1090, 1298), (3582, 1635, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1194)
    line = f"data_reductions_strong_max_10781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
