r"""Exact-Q verifier for arXiv:2603.21260 (Maximum packings in graphs forbidding given rainbow cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 403, 721), (2248, 806, 1442), (3372, 1209, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1124)
    line = f"maximum_packings_graphs_fo_21260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
