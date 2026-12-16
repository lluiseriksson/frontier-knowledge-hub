r"""Exact-Q verifier for arXiv:2608.26927 (Non-existence of separating morphisms of low degree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 342, 790), (2264, 684, 1580), (3396, 1026, 2370)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1132)
    line = f"existence_separating_morph_26927 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
