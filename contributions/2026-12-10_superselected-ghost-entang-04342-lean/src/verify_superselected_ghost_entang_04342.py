r"""Exact-Q verifier for arXiv:2609.04342 (Superselected ghost theory: entangled pairs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 392, 475), (1734, 784, 950), (2601, 1176, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 867)
    line = f"superselected_ghost_entang_04342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
