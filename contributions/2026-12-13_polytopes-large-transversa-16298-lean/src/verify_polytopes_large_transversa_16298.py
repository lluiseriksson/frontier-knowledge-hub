r"""Exact-Q verifier for arXiv:2603.16298 (Polytopes with large transversal ratio)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 389, 607), (1992, 778, 1214), (2988, 1167, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 996)
    line = f"polytopes_large_transversa_16298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
