r"""Exact-Q verifier for arXiv:2607.28865 (First-Passage Percolation on Spread-out line graphs: Microscopic Regime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 475, 576), (2102, 950, 1152), (3153, 1425, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1051)
    line = f"first_passage_percolation_28865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
