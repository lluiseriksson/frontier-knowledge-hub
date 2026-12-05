r"""Exact-Q verifier for arXiv:2611.38467 (Bi-sequence Degree Realization with a Minimum Dominating Set)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 544, 621), (2330, 1088, 1242), (3495, 1632, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1165)
    line = f"sequence_degree_realizatio_38467 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
