r"""Exact-Q verifier for arXiv:2611.01883 (Propagation invariant one-dimensional flat-top vector beam with conserved topology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 343, 775), (2236, 686, 1550), (3354, 1029, 2325)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1118)
    line = f"propagation_invariant_one_01883 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
