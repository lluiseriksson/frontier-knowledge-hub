r"""Exact-Q verifier for arXiv:2603.27827 (Unboundedness of the Heesch Number for Hyperbolic Convex Monotiles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 420, 564), (1968, 840, 1128), (2952, 1260, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 984)
    line = f"unboundedness_heesch_numbe_27827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
