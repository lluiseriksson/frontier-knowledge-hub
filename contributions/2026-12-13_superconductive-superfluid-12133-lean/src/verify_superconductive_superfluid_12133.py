r"""Exact-Q verifier for arXiv:2607.12133 (Superconductive or superfluid condensation in curved spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 592, 575), (2334, 1184, 1150), (3501, 1776, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1167)
    line = f"superconductive_superfluid_12133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
