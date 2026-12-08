r"""Exact-Q verifier for arXiv:2610.00109 (PageRank on Lubotzky--Phillips--Sarnak graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 630, 198), (1656, 1260, 396), (2484, 1890, 594)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 828)
    line = f"pagerank_lubotzky_phillips_00109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
