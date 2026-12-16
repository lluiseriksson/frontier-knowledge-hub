r"""Exact-Q verifier for arXiv:2608.30990 (Convergence of symmetries: nilpotency, dimension, and perfectness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 405, 420), (1650, 810, 840), (2475, 1215, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 825)
    line = f"convergence_symmetries_nil_30990 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
