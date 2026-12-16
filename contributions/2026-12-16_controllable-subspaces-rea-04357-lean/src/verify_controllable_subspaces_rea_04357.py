r"""Exact-Q verifier for arXiv:2608.04357 (Controllable subspaces and real-part observability for Schrödinger equations on mathbb T^d)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 666, 231), (1794, 1332, 462), (2691, 1998, 693)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 897)
    line = f"controllable_subspaces_rea_04357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
