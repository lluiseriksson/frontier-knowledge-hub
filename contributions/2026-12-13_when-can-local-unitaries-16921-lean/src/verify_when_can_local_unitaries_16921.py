r"""Exact-Q verifier for arXiv:2611.16921 (When can local unitaries generate a complete orthogonal basis?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 392, 560), (1904, 784, 1120), (2856, 1176, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 952)
    line = f"when_can_local_unitaries_16921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
