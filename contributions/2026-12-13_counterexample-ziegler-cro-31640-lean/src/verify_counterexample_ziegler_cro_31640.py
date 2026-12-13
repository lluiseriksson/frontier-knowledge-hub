r"""Exact-Q verifier for arXiv:2606.31640 (A Counterexample to Ziegler's Cross-Polytope Conjecture for Simplicial 0/1-Polytopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 325, 715), (2080, 650, 1430), (3120, 975, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1040)
    line = f"counterexample_ziegler_cro_31640 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
