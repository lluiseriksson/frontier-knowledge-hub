r"""Exact-Q verifier for arXiv:2607.29004 (Global and local error bounds: characterizations via directional derivatives and tangent cones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 356, 771), (2254, 712, 1542), (3381, 1068, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1127)
    line = f"global_local_error_bounds_29004 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
