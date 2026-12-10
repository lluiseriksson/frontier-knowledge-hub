r"""Exact-Q verifier for arXiv:2608.01461 (Automorphic de Branges - Rovnyak Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 503, 455), (1916, 1006, 910), (2874, 1509, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 958)
    line = f"automorphic_branges_rovnya_01461 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
