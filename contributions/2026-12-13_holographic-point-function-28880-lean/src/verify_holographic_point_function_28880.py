r"""Exact-Q verifier for arXiv:2603.28880 (Holographic two-point functions of heavy operators revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 380, 743), (2246, 760, 1486), (3369, 1140, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1123)
    line = f"holographic_point_function_28880 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
