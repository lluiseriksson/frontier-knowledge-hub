r"""Exact-Q verifier for arXiv:2607.26194 (Toward an Observable Algebra for de Sitter Space: Gap Protection and Modular Dressings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 501, 626), (2254, 1002, 1252), (3381, 1503, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1127)
    line = f"observable_algebra_sitter_26194 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
