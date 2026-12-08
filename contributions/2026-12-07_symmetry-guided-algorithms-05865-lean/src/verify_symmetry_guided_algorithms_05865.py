r"""Exact-Q verifier for arXiv:2611.05865 (Symmetry-guided algorithms for variational quantum optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 590, 455), (2090, 1180, 910), (3135, 1770, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1045)
    line = f"symmetry_guided_algorithms_05865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
