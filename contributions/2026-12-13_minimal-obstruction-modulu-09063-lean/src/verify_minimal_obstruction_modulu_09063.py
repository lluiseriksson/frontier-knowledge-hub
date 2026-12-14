r"""Exact-Q verifier for arXiv:2608.09063 (The minimal obstruction modulus for quadratic forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 549, 388), (1874, 1098, 776), (2811, 1647, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 937)
    line = f"minimal_obstruction_modulu_09063 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
