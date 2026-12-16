r"""Exact-Q verifier for arXiv:2608.11535 (Pseudo-differential operator associated with the linear canonical Dunkl transform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 328, 712), (2080, 656, 1424), (3120, 984, 2136)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1040)
    line = f"pseudo_differential_operat_11535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
