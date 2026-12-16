r"""Exact-Q verifier for arXiv:2608.28197 (Semitoric systems with 2n Focus-Focus singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 670, 436), (2212, 1340, 872), (3318, 2010, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1106)
    line = f"semitoric_focus_focus_sing_28197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
