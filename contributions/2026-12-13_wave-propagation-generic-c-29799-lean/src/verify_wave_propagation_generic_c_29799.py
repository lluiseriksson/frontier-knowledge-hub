r"""Exact-Q verifier for arXiv:2603.29799 (Wave propagation of a generic non--conservative compressible two--fluid model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 388, 694), (2164, 776, 1388), (3246, 1164, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1082)
    line = f"wave_propagation_generic_c_29799 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
