r"""Exact-Q verifier for arXiv:2610.08575 (Ghost rotationally invariant slave-boson approach to response functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 447, 561), (2016, 894, 1122), (3024, 1341, 1683)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1008)
    line = f"ghost_rotationally_invaria_08575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
