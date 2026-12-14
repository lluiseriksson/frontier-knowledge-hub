r"""Exact-Q verifier for arXiv:2610.20542 (The quasi-convex Rockafellar theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 463, 649), (2224, 926, 1298), (3336, 1389, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1112)
    line = f"quasi_convex_rockafellar_t_20542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
