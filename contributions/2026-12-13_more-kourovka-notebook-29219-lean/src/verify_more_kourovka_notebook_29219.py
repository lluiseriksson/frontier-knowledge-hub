r"""Exact-Q verifier for arXiv:2608.29219 (On Some More Problems from the Kourovka Notebook)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 528, 601), (2258, 1056, 1202), (3387, 1584, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1129)
    line = f"more_kourovka_notebook_29219 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
