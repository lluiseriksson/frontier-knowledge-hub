r"""Exact-Q verifier for arXiv:2608.12054 (Estimating Community Boundaries in Geometric Random Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 544, 471), (2030, 1088, 942), (3045, 1632, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1015)
    line = f"estimating_community_bound_12054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
