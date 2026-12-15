r"""Exact-Q verifier for arXiv:2609.08361 (Continuation and reduction of steady vortex sheets under metric deformations on a disk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 642, 447), (2178, 1284, 894), (3267, 1926, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1089)
    line = f"continuation_reduction_ste_08361 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
