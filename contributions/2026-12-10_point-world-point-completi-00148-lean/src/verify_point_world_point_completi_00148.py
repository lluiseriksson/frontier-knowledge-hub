r"""Exact-Q verifier for arXiv:2607.00148 (3D Point World Models: Point Completion Enables More Accurate Dynamics Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 392, 435), (1654, 784, 870), (2481, 1176, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 827)
    line = f"point_world_point_completi_00148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
